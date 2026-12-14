PAPER = "#FAFAF7"
PAPER_ALT = "#F1EFE7"
INK = "#1C2541"
INK_SOFT = "#4A5578"
STAMP_GREEN = "#2E7D6B"
STAMP_AMBER = "#A87410"
STAMP_RED = "#B5442E"
RULE = "#D8D3C4"

FONT_DISPLAY = "'Fraunces', Georgia, serif"
FONT_BODY = "'Inter', -apple-system, sans-serif"
FONT_MONO = "'IBM Plex Mono', 'Courier New', monospace"

GOOGLE_FONTS_URL = (
    "https://fonts.googleapis.com/css2?"
    "family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,700&"
    "family=Inter:wght@400;500;600&"
    "family=IBM+Plex+Mono:wght@400;500;600&display=swap"
)


def score_ink(score: int) -> str:
    if score >= 75:
        return STAMP_GREEN
    if score >= 50:
        return STAMP_AMBER
    return STAMP_RED


# Chip colours as (background, text, border). Opaque on purpose: translucent tints
# turn unreadable when the page behind them is dark.
CHIP_MATCH = ("#DDEFE9", "#1F5A4C", "#9CCBBE")
CHIP_MISSING = ("#F6DDD6", "#8C351F", "#E3A898")
CHIP_KEYWORD = ("#E3E6F0", "#1C2541", "#B6BDD3")
