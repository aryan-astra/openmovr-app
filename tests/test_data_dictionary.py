"""Page tests for the public data dictionary."""

from pathlib import Path

from streamlit.testing.v1 import AppTest

PAGE = Path(__file__).resolve().parents[1] / "pages" / "3_Data_Dictionary.py"


def test_clear_all_filters() -> None:
    """Reset every sidebar filter and restore the fields after an empty search."""
    app = AppTest.from_file(str(PAGE), default_timeout=60).run()
    assert not app.exception and not app.error
    fields = app.selectbox(key="dd_field_select").options
    assert fields
    app.session_state["other_page"] = "unchanged"

    for dropdown in app.sidebar.selectbox:
        dropdown.select_index(1)
    app.text_input(key="dd_search").input("no_such_dictionary_field").run()
    assert not app.exception and not app.error
    assert all(dropdown.value != "All" for dropdown in app.sidebar.selectbox)
    assert any("No fields match" in warning.value for warning in app.warning)

    app.button(key="dd_reset").click().run()
    assert not app.exception and not app.error
    assert [dropdown.value for dropdown in app.sidebar.selectbox] == ["All"] * 5
    assert app.text_input(key="dd_search").value == ""
    assert app.selectbox(key="dd_field_select").options == fields
    assert app.session_state["other_page"] == "unchanged"
