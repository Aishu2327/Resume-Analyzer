"""
Guards the fixes for two real UI failures:
  1. Text invisible because the page background and the text colour were set by
     different systems (our CSS vs Streamlit's dark mode).
  2. Sidebar unrecoverable because our CSS hid the header that holds its toggle.
"""
import sys
import tomllib
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(APP_DIR))

from ui import theme as T


def _lum(h):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def _contrast(a, b):
    hi, lo = max(_lum(a), _lum(b)), min(_lum(a), _lum(b))
    return (hi + 0.05) / (lo + 0.05)


def _theme_cfg():
    with open(APP_DIR / ".streamlit" / "config.toml", "rb") as f:
        return tomllib.load(f)


def test_config_forces_the_light_theme_with_our_palette():
    cfg = _theme_cfg()
    assert cfg["theme"]["base"] == "light"
    assert cfg["theme"]["backgroundColor"].lower() == T.PAPER.lower()
    assert cfg["theme"]["secondaryBackgroundColor"].lower() == T.PAPER_ALT.lower()
    assert cfg["theme"]["textColor"].lower() == T.INK.lower()


def test_toolbar_is_minimal_not_hidden():
    assert _theme_cfg()["client"]["toolbarMode"] == "minimal"


def _run_inject_css(theme_base):
    """Run inject_css() with st.get_option('theme.base') faked; return (css, sidebar_notes)."""
    from types import SimpleNamespace
    from unittest.mock import patch
    import ui.styles as styles

    css, notes = [], []
    fake_sidebar = SimpleNamespace(caption=notes.append)
    with patch.object(styles.st, "markdown", lambda body, **kw: css.append(body)), \
         patch.object(styles.st, "get_option", lambda key: theme_base), \
         patch.object(styles.st, "sidebar", fake_sidebar):
        styles.inject_css()
    return "".join(css), notes


def test_stylesheet_never_hides_the_header_or_toolbar():
    for mode in ("light", None):
        css, _ = _run_inject_css(mode)
        assert "visibility: hidden" not in css and "visibility:hidden" not in css
        assert "stToolbar" not in css, "stToolbar contains the expand-sidebar button"
        assert "stAppDeployButton" in css  # clutter is still removed


def test_stylesheet_never_sets_page_or_text_colours():
    """The old bug: our CSS set the page background while Streamlit's dark mode set the
    text colour, leaving white text on a light page. Colours must come from ONE place."""
    for mode in ("light", None):
        css, _ = _run_inject_css(mode)
        assert ".stApp {" not in css and "background-color" not in css
        assert "!important" not in css


def test_sidebar_close_button_is_hidden_on_desktop_only():
    css, _ = _run_inject_css("light")
    assert 'stSidebarCollapseButton' in css
    # wrapped in a min-width media query so phones can still close the overlay
    assert css.index("@media (min-width: 768px)") < css.index("stSidebarCollapseButton")


def test_user_is_told_when_the_theme_file_did_not_load():
    _, notes_loaded = _run_inject_css("light")
    _, notes_missing = _run_inject_css(None)
    assert notes_loaded == []
    assert len(notes_missing) == 1 and "run.bat" in notes_missing[0]


def test_body_text_is_readable_on_page_and_sidebar():
    assert _contrast(T.INK, T.PAPER) >= 4.5
    assert _contrast(T.INK, T.PAPER_ALT) >= 4.5


def test_skill_chips_are_readable():
    for bg, fg, _ in (T.CHIP_MATCH, T.CHIP_MISSING, T.CHIP_KEYWORD):
        assert _contrast(fg, bg) >= 4.5


def test_score_stamp_colours_are_readable_as_large_text():
    for c in (T.STAMP_GREEN, T.STAMP_AMBER, T.STAMP_RED):
        assert _contrast(c, T.PAPER) >= 3.0
