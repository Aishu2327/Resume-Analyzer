"""
Custom CSS for Resume Genius. Call inject_css() once per page.

Design rule, learned the hard way: this stylesheet does NOT set page, sidebar or
body-text colours. Those come from the theme in .streamlit/config.toml, so text and
background can never end up the same colour (which is what made text invisible when
the browser was in dark mode). Here we only add fonts, the score stamp, skill chips,
and the divider -- all of which stay readable on either a light or a dark page.

We also do NOT hide <header> or the toolbar: in current Streamlit versions they hold
the button that re-opens a collapsed sidebar.
"""

import streamlit as st
from ui.theme import (
    FONT_DISPLAY, FONT_BODY, FONT_MONO, GOOGLE_FONTS_URL,
    CHIP_MATCH, CHIP_MISSING, CHIP_KEYWORD,
)


def _chip_css(cls: str, colors: tuple[str, str, str]) -> str:
    bg, text, border = colors
    return f".{cls} {{ background: {bg}; color: {text}; border-color: {border}; }}"


def _theme_file_loaded() -> bool:
    """True when .streamlit/config.toml was found (Streamlit only reads it from the
    folder the app is started in)."""
    try:
        return st.get_option("theme.base") == "light"
    except Exception:
        return False


THEME_NOTE = "Design theme not loaded - showing your system's default colours. Start the app from the App folder (or double-click run.bat)."


def inject_css() -> None:
    if not _theme_file_loaded():
        st.sidebar.caption(THEME_NOTE)
    st.markdown(
        f"""
        <style>
        @import url('{GOOGLE_FONTS_URL}');

        h1, h2, h3 {{ font-family: {FONT_DISPLAY}; letter-spacing: -0.01em; }}

        /* Keep the header (it holds the sidebar toggle) but drop the clutter. */
        header[data-testid="stHeader"] {{ background: transparent; }}
        footer, [data-testid="stAppDeployButton"], [data-testid="stDecoration"] {{ display: none; }}

        /* The sidebar is the app's navigation, so it stays open on desktop. On narrow
           screens it is an overlay, so the close button is left alone there. */
        @media (min-width: 768px) {{
            [data-testid="stSidebarCollapseButton"] {{ display: none; }}
        }}

        .rg-eyebrow {{
            font-family: {FONT_MONO}; font-size: 0.72rem; letter-spacing: 0.14em;
            text-transform: uppercase; opacity: 0.7; margin-bottom: 0.25rem;
        }}

        .rg-chip-row {{ display: flex; flex-wrap: wrap; gap: 0.4rem; margin-top: 0.4rem; }}
        .rg-chip {{
            font-family: {FONT_MONO}; font-size: 0.8rem; padding: 0.22rem 0.65rem;
            border-radius: 999px; border: 1px solid transparent; display: inline-block;
        }}
        {_chip_css("rg-chip-match", CHIP_MATCH)}
        {_chip_css("rg-chip-missing", CHIP_MISSING)}
        {_chip_css("rg-chip-keyword", CHIP_KEYWORD)}

        .rg-stamp-wrap {{ display: flex; justify-content: center; padding: 0.5rem 0 1rem; }}
        .rg-stamp {{
            width: 168px; height: 168px; border-radius: 50%; border: 3px solid var(--stamp-color);
            display: flex; flex-direction: column; align-items: center; justify-content: center;
            transform: rotate(-6deg); position: relative; font-family: {FONT_MONO};
            color: var(--stamp-color);
        }}
        .rg-stamp::before {{
            content: ""; position: absolute; top: 8px; left: 8px; right: 8px; bottom: 8px;
            border: 1px solid var(--stamp-color); border-radius: 50%; opacity: 0.55;
        }}
        .rg-stamp-score {{ font-size: 2.4rem; font-weight: 600; line-height: 1; }}
        .rg-stamp-label {{ font-size: 0.62rem; letter-spacing: 0.12em; text-transform: uppercase; margin-top: 0.35rem; }}

        .rg-rule {{ border: none; border-top: 1px solid rgba(128, 128, 128, 0.35); margin: 1.4rem 0; }}
        </style>
        """,
        unsafe_allow_html=True,
    )
