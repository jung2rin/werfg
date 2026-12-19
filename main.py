import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(page_title="합리적 의심", page_icon="⚖️", layout="wide")
folder = Path(__file__).resolve().parent
html = (folder / "index.html").read_text(encoding="utf-8")
js = (folder / "game-v12.js").read_text(encoding="utf-8")
html = html.replace('<script src="./game-v12.js"></script>', "<script>\n" + js + "\n</script>")
components.html(html, height=900, scrolling=True)
