"""
Reusable visual components built on top of ui/styles.py tokens.

NOTE on a bug that was here before: card_start()/card_end() used to open and
close a raw HTML <div> across TWO separate st.markdown() calls, with real
Streamlit widgets rendered in between. Browsers don't reliably nest content
that way -- each st.* call renders as its own sibling block in the page, so
the open/close div tags didn't actually wrap anything, and rendered as empty
boxes. Fixed by using Streamlit's native st.container(border=True) instead,
via the `card()` context manager below -- real nesting, guaranteed to work.
"""

from contextlib import contextmanager

import streamlit as st
from ui.theme import score_ink


def eyebrow(text: str) -> None:
    st.markdown(f'<div class="rg-eyebrow">{text}</div>', unsafe_allow_html=True)


def score_stamp(score: int, label: str = "ATS SCORE") -> None:
    """Render the ATS score as a rotated rubber-stamp badge -- single
    self-contained markdown call, safe from the div-nesting issue above."""
    color = score_ink(score)
    st.markdown(
        f"""
        <div class="rg-stamp-wrap">
            <div class="rg-stamp" style="--stamp-color:{color};">
                <div class="rg-stamp-score">{score}</div>
                <div class="rg-stamp-label">{label}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def skill_chip_row(skills, kind: str = "match") -> None:
    css_class = {"match": "rg-chip-match", "missing": "rg-chip-missing", "keyword": "rg-chip-keyword"}[kind]
    if not skills:
        st.caption("None found.")
        return
    chips = "".join(f'<span class="rg-chip {css_class}">{s}</span>' for s in skills)
    st.markdown(f'<div class="rg-chip-row">{chips}</div>', unsafe_allow_html=True)


@contextmanager
def card(title: str | None = None):
    """Use as: with card("My Title"): st.write(...); st.write(...)

    Everything inside the `with` block renders INSIDE a real bordered
    container -- unlike the old card_start()/card_end() pair, this actually
    works, because st.container() is native Streamlit nesting.
    """
    with st.container(border=True):
        if title:
            st.markdown(f"**{title}**")
        yield


def rule() -> None:
    st.markdown('<hr class="rg-rule">', unsafe_allow_html=True)
