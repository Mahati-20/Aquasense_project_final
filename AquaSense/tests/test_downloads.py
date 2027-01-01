from io import BytesIO
from pathlib import Path

from pypdf import PdfReader
from streamlit.testing.v1 import AppTest

from aquasense.exports import report_exports
from aquasense.sources import load_sample, spreadsheet_frame


def test_homepage_demo_export_uses_assessed_status(monkeypatch):
    from types import SimpleNamespace
    from aquasense import homepage

    state = SimpleNamespace(dataset_results=[], selected_profile="River Water Quality", custom_rules={})
    monkeypatch.setattr(homepage.st, "session_state", state)
    for profile, expected in (
        ("River Water Quality", {"Good": 64, "Critical": 26}),
        ("Drinking Water Quality", {"Good": 1, "Moderate": 46, "Critical": 43}),
    ):
        state.selected_profile = profile
        source, _, _, _, data = homepage.preview()
        export = spreadsheet_frame(data, source, profile)
        assert export.overall_status.value_counts().to_dict() == expected


def test_reports_do_not_rerun_on_download():
    script = Path(__file__).resolve().parents[1] / "streamlit_app.py"
    app = AppTest.from_file(str(script), default_timeout=60).run()
    app.button(key="homeReports").click().run()
    buttons = app.get("download_button")
    assert len(buttons) == 3
    assert all(button.proto.ignore_rerun for button in buttons)
    previous = app.session_state["_report_exports"]
    app.run()
    assert app.session_state["_report_exports"] is previous


def test_session_buffers_survive_replacement_and_keep_ownership():
    state, other = {}, {}
    frame = load_sample()[0].iloc[:2].copy()

    def build(session, station, **options):
        data = frame.assign(station=station)
        sheet = spreadsheet_frame(data, "Sample", "River Water Quality")
        return report_exports(session, sheet, data.to_dict("records"), **options)

    first = build(state, "Quartz")
    assert first is build(state, "Quartz")
    second = build(other, "Jade")
    changed = build(state, "Quartz", report_type="Alert summary report")
    assert changed.pdf != first.pdf
    assert other["_report_exports"] is second
    for snapshot, own, foreign in [(first, "Quartz", "Jade"), (second, "Jade", "Quartz")]:
        assert all(isinstance(value, bytes) for value in snapshot)
        text = " ".join(page.extract_text() for page in PdfReader(BytesIO(snapshot.pdf)).pages)
        assert own in text and foreign not in text
        assert own.encode() in snapshot.csv and foreign.encode() not in snapshot.csv
