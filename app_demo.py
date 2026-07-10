"""
SafeLink AI — Digital Safety Suite (theme demo)
Run with: streamlit run app_demo.py
"""

import streamlit as st
from theme import inject_theme, risk_badge, TAN, CAPUT_MORTUUM, SLATE_GRAY

st.set_page_config(page_title="SafeLink AI", page_icon="🛡️", layout="centered")
inject_theme()

# ---------- Header ----------
st.markdown(
    f"<h1 style='text-align:center;'>🛡️ SafeLink AI</h1>"
    f"<p style='text-align:center; color:{TAN};'>Digital Safety Suite — Scam URL & Message Analyzer</p>",
    unsafe_allow_html=True,
)
st.write("")

# ---------- Sidebar navigation ----------
with st.sidebar:
    st.header("Digital Safety Suite")
    module = st.radio(
        "Choose a module",
        ["🔗 SafeLink (URL Checker)", "📰 Fake News Checker", "📷 QR Code Scanner"],
    )
    st.markdown("---")
    st.caption("Built for PYIIC 2026")

# ---------- Main input card ----------
st.markdown('<div class="safelink-card">', unsafe_allow_html=True)
st.subheader("Check a link or message")
url_input = st.text_input("Paste a URL or suspicious message text")
check = st.button("Analyze")
st.markdown("</div>", unsafe_allow_html=True)

# ---------- Mock result (replace with your real scoring engine) ----------
if check and url_input:
    # placeholder scoring logic for demo purposes only
    score = sum(bad in url_input.lower() for bad in ["free", "win", "login", "bit.ly", "verify"])
    if score == 0:
        level, label = "safe", "LOW RISK"
    elif score == 1:
        level, label = "suspicious", "MEDIUM RISK"
    else:
        level, label = "danger", "HIGH RISK"

    st.markdown('<div class="safelink-card">', unsafe_allow_html=True)
    st.markdown(f"**Result:** {risk_badge(level, label)}", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    col1.metric("Risk score", f"{score}/5")
    col2.metric("Suspicious keywords", score)
    col3.metric("Confidence", "82%")

    if level == "danger":
        st.markdown(
            f"<p style='color:{CAPUT_MORTUUM}; font-weight:600;'>⚠️ This link shows strong signs of phishing. Do not enter personal information.</p>",
            unsafe_allow_html=True,
        )
    elif level == "suspicious":
        st.markdown(
            f"<p style='color:{SLATE_GRAY}; font-weight:600;'>This link has some red flags — proceed with caution.</p>",
            unsafe_allow_html=True,
        )
    else:
        st.success("No major red flags detected.")
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<p class="safelink-footer">SafeLink AI · Digital Safety Suite · PYIIC 2026</p>', unsafe_allow_html=True)
