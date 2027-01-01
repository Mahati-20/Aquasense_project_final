"""Manual-entry retries must use the current form values and persist exactly once."""
import json
import sqlite3
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from aquasense.engine import INPUT_BOUNDS


@pytest.fixture
def manual():
    script = Path(__file__).resolve().parents[1] / "streamlit_app.py"
    app = AppTest.from_file(str(script), default_timeout=60).run()
    app.button(key="homeStart").click().run()
    app.button(key="btn_select_user").click().run()
    assert not app.exception
    return app


def submit(app, station):
    app.text_input[0].set_value(station)
    next(b for b in app.button if b.label == "Process and Save Reading").click().run()
    assert not app.exception
    with sqlite3.connect(app.session_state._private_store) as db:
        rows = db.execute("SELECT payload FROM observations WHERE mode='Manual' ORDER BY id").fetchall()
    db.close()
    assert len(rows) == len(app.session_state.user_rows)
    return [json.loads(row[0]) for row in rows]


def test_first_correction_is_saved(manual):
    original_id = manual.text_input[0].id
    assert submit(manual, "") == []
    assert manual.error
    saved = submit(manual, "Sample Alpha")
    assert manual.text_input[0].id == original_id
    assert not manual.error
    assert [r["station"] for r in saved] == ["Sample Alpha"]
    manual.run()
    assert len(manual.session_state.user_rows) == 1


def test_station_boundaries_and_recovery(manual):
    assert submit(manual, "A")[0]["station"] == "A"
    for invalid in ("   ", "X" * 121, "Bad\x00Station", "Bad\tStation"):
        assert len(submit(manual, invalid)) == 1
        assert manual.error
        assert manual.session_state.manual_station == "A"
    longest = "水" * 120
    assert [r["station"] for r in submit(manual, longest)] == ["A", longest]
    assert not manual.error
    assert submit(manual, "  नदी West  ")[-1]["station"] == "नदी West"


def test_all_omitted_then_one_zero(manual):
    for box in manual.checkbox:
        box.check()
    assert submit(manual, "Sample") == []
    assert manual.error
    manual.checkbox(key="omit_ph").uncheck()
    manual.number_input[0].set_value(0.0)
    saved, = submit(manual, "Corrected")
    assert saved["station"] == "Corrected"
    assert saved["pH"] == 0
    assert all(saved[name] is None for name in INPUT_BOUNDS if name != "pH")


def test_inclusive_measurement_limits(manual):
    assert len(manual.number_input) == len(INPUT_BOUNDS)
    for index in (0, 1):
        for field, limits in zip(manual.number_input, INPUT_BOUNDS.values(), strict=True):
            field.set_value(float(limits[index]))
        saved = submit(manual, f"Boundary {index}")
        assert len(saved) == index + 1
        for name, limits in INPUT_BOUNDS.items():
            assert saved[-1][name] == limits[index]
