"""
theme.py — SafeLink AI / Digital Safety Suite color theme
-----------------------------------------------------------
Drop this file into your project and call inject_theme() at the
top of your app.py (right after st.set_page_config()).

Palette:
  Space Cadet     #25344F  (dark navy)   -> backgrounds, headers
  Slate Gray      #617891  (muted blue)  -> cards, borders, secondary text
  Tan             #D5B893  (warm beige)  -> accents, "safe" status, buttons
  Coffee          #6F4D38  (brown)       -> body text on light surfaces
  Caput Mortuum   #632024  (deep maroon) -> "danger/high-risk" status, alerts
"""

import streamlit as st

# ---- Palette constants: import these anywhere you need a color ----
SPACE_CADET = "#25344F"
SLATE_GRAY = "#617891"
TAN = "#D5B893"
COFFEE = "#6F4D38"
CAPUT_MORTUUM = "#632024"
CREAM = "#F5EFE6"  # supporting neutral, not from palette, used for text-on-dark

# Risk-level color mapping — reuse across every module in the Digital Safety Suite
RISK_COLORS = {
    "safe": TAN,
    "suspicious": SLATE_GRAY,
    "danger": CAPUT_MORTUUM,
}


def inject_theme():
    """Call once per page to apply the SafeLink AI visual identity."""
    st.markdown(
        f"""
        <style>
        /* ---------- App background & base text ---------- */
        .stApp {{
            background-color: {SPACE_CADET};
            color: {CREAM};
        }}

        /* ---------- Sidebar ---------- */
        section[data-testid="stSidebar"] {{
            background-color: {SLATE_GRAY};
        }}
        section[data-testid="stSidebar"] * {{
            color: {CREAM} !important;
        }}

        /* ---------- Headings ---------- */
        h1, h2, h3 {{
            color: {TAN} !important;
            font-weight: 700;
        }}

        /* ---------- Buttons ---------- */
        .stButton > button {{
            background-color: {TAN};
            color: {SPACE_CADET};
            border: none;
            border-radius: 8px;
            font-weight: 600;
            padding: 0.5em 1.2em;
            transition: 0.2s ease;
        }}
        .stButton > button:hover {{
            background-color: {CREAM};
            color: {SPACE_CADET};
        }}

        /* ---------- Text input ---------- */
        .stTextInput > div > div > input {{
            background-color: {SLATE_GRAY};
            color: {CREAM};
            border-radius: 6px;
            border: 1px solid {TAN};
        }}

        /* ---------- Custom card container ---------- */
        .safelink-card {{
            background-color: {SLATE_GRAY};
            border-radius: 12px;
            padding: 1.2em 1.5em;
            margin-bottom: 1em;
            border-left: 6px solid {TAN};
        }}

        /* ---------- Risk badges ---------- */
        .risk-badge {{
            display: inline-block;
            padding: 0.3em 0.9em;
            border-radius: 20px;
            font-weight: 700;
            font-size: 0.85em;
            color: {CREAM};
        }}
        .risk-safe {{ background-color: {TAN}; color: {SPACE_CADET}; }}
        .risk-suspicious {{ background-color: {SLATE_GRAY}; border: 1px solid {TAN}; }}
        .risk-danger {{ background-color: {CAPUT_MORTUUM}; }}

        /* ---------- Metric widgets ---------- */
        div[data-testid="stMetric"] {{
            background-color: {SLATE_GRAY};
            border-radius: 10px;
            padding: 0.8em;
        }}

        /* ---------- Footer / caption text ---------- */
        .safelink-footer {{
            color: {SLATE_GRAY};
            font-size: 0.8em;
            text-align: center;
            margin-top: 2em;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def risk_badge(level: str, label: str = None) -> str:
    """
    Returns HTML for a colored risk badge.
    level: 'safe' | 'suspicious' | 'danger'
    """
    label = label or level.upper()
    css_class = {
        "safe": "risk-safe",
        "suspicious": "risk-suspicious",
        "danger": "risk-danger",
    }.get(level, "risk-suspicious")
    return f'<span class="risk-badge {css_class}">{label}</span>'
