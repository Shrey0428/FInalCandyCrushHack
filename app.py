import streamlit as st
from pathlib import Path

st.set_page_config(page_title="Vangelico Practice", layout="wide")

st.title("🎮 Vangelico Block Hack — Practice")
st.caption("11×8 • 3 colors • groups ≥2 • no diagonals • gravity down → shift left")

html_path = Path("vangelico_practice.html")
if not html_path.exists():
    st.error("`vangelico_practice.html` is missing in the repo root.")
    st.stop()

html = html_path.read_text(encoding="utf-8")

# Make the embed wide and scrollable so larger zoom doesn't get clipped.
st.components.v1.html(html, height=1100, scrolling=True)
