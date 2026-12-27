# """IntelliDigiLand web app: a landing page and the converter."""
# import os

# import pandas as pd
# import requests
# import streamlit as st

# API_URL = os.getenv("API_URL", "http://127.0.0.1:8001")

# st.set_page_config(page_title="IntelliDigiLand", page_icon="📜", layout="wide")

# STYLE = """<style>
# @import url('https://fonts.googleapis.com/css2?family=Kalam&family=Manrope:wght@400;600;800&display=swap');
# .idl { font-family: Manrope, sans-serif; color: #101418; }
# .idl h1 { font-size: clamp(2.1rem, 5.5vw, 4.2rem); line-height: 1.12; font-weight: 800;
#           text-align: center; margin: 0 auto; max-width: 850px; padding: 0; }
# .idl h2 { font-size: clamp(1.5rem, 3vw, 2.3rem); text-align: center; margin: 56px 0 24px; }
# .hero { padding: clamp(32px, 7vw, 80px) 16px; border-radius: 28px;
#         background: linear-gradient(135deg, #dbe9f6 0%, #eef0f8 50%, #fbe3e3 100%); }
# .lead { text-align: center; font-size: 1.1rem; max-width: 600px; margin: 20px auto 0; }
# .compare { display: grid; grid-template-columns: 1fr auto 1fr; gap: 18px; align-items: center; }
# .card { border-radius: 18px; padding: 18px; min-width: 0; box-shadow: 0 14px 40px #2030501f; }
# .paper { background: #f6efdc; font-family: Kalam, cursive; color: #1d2a5b; transform: rotate(-1.2deg); }
# .digital { background: #fff; }
# .tag { font: 800 .72rem Manrope, sans-serif; letter-spacing: .1em; text-transform: uppercase;
#        color: #6b7280; margin-bottom: 10px; }
# .idl table { width: 100%; border-collapse: collapse; font-size: .95rem; margin: 0; }
# .idl th, .idl td { padding: 9px 6px; text-align: left; }
# .paper th, .paper td { border: 1px solid #8a7f66; }
# .digital th, .digital td { border: 0; border-bottom: 1px solid #e5e7eb; }
# .arrow { font-size: 2rem; }
# .grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
# .step { background: #f5f7fb; border-radius: 18px; padding: 22px; }
# .step b { display: block; font-size: 1.15rem; margin: 8px 0; }
# .num { display: inline-grid; place-items: center; width: 36px; height: 36px;
#        border-radius: 50%; background: #101418; color: #fff; font-weight: 800; }
# .note { text-align: center; color: #6b7280; font-size: .85rem; margin-top: 14px; }
# .stButton button, .stDownloadButton button { border-radius: 999px; min-height: 46px; padding: 0 26px; }
# @media (max-width: 760px) {
#   .compare, .grid { grid-template-columns: 1fr; }
#   .arrow { text-align: center; transform: rotate(90deg); }
#   .block-container { padding-left: 1rem; padding-right: 1rem; }
#   .stButton button, .stDownloadButton button { width: 100%; }
# }
# /* Animations: only for people who have not asked for reduced motion */
# @media (prefers-reduced-motion: no-preference) {
#   .hero { background-size: 220% 220%; animation: glow 9s ease-in-out infinite alternate; }
#   .hero h1 { animation: rise .8s ease both; }
#   .hero .lead { animation: rise .8s .2s ease both; }
#   .paper { position: relative; overflow: hidden; }
#   .paper::after { content: ""; position: absolute; left: 0; right: 0; height: 60px; top: -60px;
#     background: linear-gradient(transparent, #4f8cff55); border-bottom: 2px solid #4f8cff;
#     animation: scan 4s ease-in-out infinite; }
#   .digital tr { animation: rise .6s ease both; }
#   .digital tr:nth-child(2) { animation-delay: .25s; }
#   .digital tr:nth-child(3) { animation-delay: .5s; }
#   .digital tr:nth-child(4) { animation-delay: .75s; }
#   .step { transition: transform .25s, box-shadow .25s; }
#   .step:hover { transform: translateY(-6px); box-shadow: 0 16px 36px #2030502b; }
# }
# @keyframes glow { from { background-position: 0% 0%; } to { background-position: 100% 100%; } }
# @keyframes rise { from { opacity: 0; transform: translateY(18px); } to { opacity: 1; transform: none; } }
# @keyframes scan { 0% { top: -60px; } 80%, 100% { top: 100%; } }
# </style>"""

# COPY_STYLE = """<style>
# .copy { overflow-x: auto; background: white; color: black; padding: 14px;
#         border: 1px solid #e5e7eb; border-radius: 14px; }
# .copy table { border-collapse: collapse; width: 100%; min-width: 900px; font-size: 13px; }
# .copy th, .copy td { border: 1px solid black; padding: 4px; vertical-align: top; }
# </style>"""

# # Made-up sample data: no real owner or plot.
# ROWS = [("101", "0.40", "रमा देवी", "गेहूँ"),
#         ("102", "0.25", "मोहन लाल", "चना"),
#         ("103", "0.75", "सीता बाई", "सोयाबीन")]
# HEAD = "<tr><th>क्रमांक</th><th>क्षेत्रफल</th><th>नाम</th><th>फसल</th></tr>"
# BODY = "".join("<tr>" + "".join(f"<td>{v}</td>" for v in row) + "</tr>" for row in ROWS)

# HEADINGS = {
#     "page": "Page",
#     "serial_number": "(1) क्रमांक",
#     "plot_area": "(2) क्षेत्रफल",
#     "landowner_details": "(3) कब्जेदार का विवरण",
#     "related_owner_details": "(4) पट्टेदार / उप-पट्टेदार",
#     "crop_name": "(5) फसल का नाम",
#     "crop_area": "(6) फसल क्षेत्रफल",
# }


# def home():
#     st.html(STYLE + """<div class="idl"><div class="hero">
#       <h1>From paper land records to digital copies</h1>
#       <p class="lead">Upload a photo or PDF of a Hindi land record. Get an editable
#       table you can check, correct and download.</p></div></div>""")
#     _, middle, _ = st.columns([2, 1, 2])
#     if middle.button("Convert a record", type="primary", width="stretch"):
#         st.switch_page(convert_page)

#     st.html(STYLE + f"""<div class="idl">
#       <h2>From this to this</h2>
#       <div class="compare">
#         <div class="card paper"><div class="tag">Handwritten register</div>
#           <table>{HEAD}{BODY}</table></div>
#         <div class="arrow">→</div>
#         <div class="card digital"><div class="tag">Digital copy</div>
#           <table>{HEAD}{BODY}</table></div>
#       </div>
#       <p class="note">Illustration with made-up data, not a real result.</p>
#       <h2>How it works</h2>
#       <div class="grid">
#         <div class="step"><span class="num">1</span><b>Upload</b>
#           A clear, flat photo, scan or PDF of the record.</div>
#         <div class="step"><span class="num">2</span><b>Extract</b>
#           The Surya OCR model reads the text and table.</div>
#         <div class="step"><span class="num">3</span><b>Review</b>
#           Compare with the original, fix mistakes and download.</div>
#       </div>
#       <p class="note">Handwritten text and numbers can be misread. Check every value.
#       This is not a certified land record.</p></div>""")


# def convert():
#     st.html(STYLE)
#     st.title("Convert a record")
#     file = st.file_uploader("Upload a photo, scan or PDF",
#                             type=["pdf", "jpg", "jpeg", "png"])
#     if file is None:
#         st.session_state.pop("data", None)
#         return

#     if st.session_state.get("file_id") != file.file_id:
#         st.session_state.pop("data", None)
#         st.session_state["file_id"] = file.file_id

#     if st.button("Extract records", type="primary"):
#         with st.spinner("Reading the document. This can take a few minutes..."):
#             try:
#                 response = requests.post(
#                     f"{API_URL}/predict",
#                     files={"file": (file.name, file.getvalue())},
#                     timeout=900,
#                 )
#                 response.raise_for_status()
#                 st.session_state["data"] = response.json()["data"]
#             except requests.RequestException as error:
#                 st.error(f"Could not process the file: {error}")

#     data = st.session_state.get("data")
#     if data is None:
#         return

#     st.info("Check every name and number against the original before using it.")
#     for warning in data["warnings"]:
#         st.warning(warning)

#     for column, title, key in zip(
#         st.columns(2),
#         ["Current location", "Location as per record"],
#         ["current_location", "record_location"],
#     ):
#         with column.container(border=True):
#             st.subheader(title)
#             for name, value in data[key].items():
#                 st.write(f"**{name.title()}:** {value or 'Not found'}")

#     records, copy, original = st.tabs(["Edit records", "Digital copy", "Original"])

#     with records:
#         if data["land_records"]:
#             table = st.data_editor(
#                 pd.DataFrame(data["land_records"]).rename(columns=HEADINGS),
#                 hide_index=True,
#             )
#             st.download_button(
#                 "Download CSV",
#                 table.to_csv(index=False).encode("utf-8-sig"),
#                 file_name="land_records.csv",
#                 mime="text/csv",
#             )
#         else:
#             st.write("No records were found in this document.")

#     with copy:
#         pages = "".join(f'<div class="copy">{p}</div>'
#                         for p in data.get("document_html", []))
#         if pages:
#             st.html(COPY_STYLE + pages)
#             st.caption("This shows the OCR reading. Table edits are not applied here.")
#             st.download_button(
#                 "Download digital copy",
#                 f'<meta charset="utf-8">{COPY_STYLE}{pages}',
#                 file_name="digital_copy.html",
#                 mime="text/html",
#             )
#         else:
#             st.write("Not available. Update table_extractor.py and restart the API.")

#     with original:
#         if file.type.startswith("image/"):
#             st.image(file.getvalue())
#         else:
#             st.write("Preview is available for images only.")


# home_page = st.Page(home, title="Home", default=True)
# convert_page = st.Page(convert, title="Convert", url_path="convert")
# st.navigation([home_page, convert_page], position="top").run()





"""IntelliDigiLand - AI-Powered Land Record Digitization System.

Streamlit frontend: a landing page and the document conversion workspace.

Backend contract (unchanged):
    POST {API_URL}/predict   multipart form, field name ``file``
    -> {"data": {"warnings": [...], "current_location": {...},
                 "record_location": {...}, "land_records": [...],
                 "document_html": [...]}}

File layout:
    1. Configuration and constants
    2. Design system (CSS)
    3. Small HTML helpers (icons, cards, notices)
    4. Shared layout (brand, footer)
    5. Home page
    6. Convert page (upload -> extract -> review)
    7. Navigation
"""
from __future__ import annotations

import html
import os
import time
from concurrent.futures import ThreadPoolExecutor

import pandas as pd
import requests
import streamlit as st

# ─────────────────────────────────────────────────────────────────────────────
# 1. Configuration and constants
# ─────────────────────────────────────────────────────────────────────────────
API_URL = os.getenv("API_URL", "http://127.0.0.1:8001")
REQUEST_TIMEOUT = 900  # seconds; OCR on long PDFs can take several minutes
ACCEPTED_TYPES = ["pdf", "jpg", "jpeg", "png"]

st.set_page_config(
    page_title="IntelliDigiLand · Land Record Digitization",
    page_icon="📜",
    layout="wide",
)

# Column headings shown in the editable table and in the CSV download.
HEADINGS = {
    "page": "Page",
    "serial_number": "(1) क्रमांक",
    "plot_area": "(2) क्षेत्रफल",
    "landowner_details": "(3) कब्जेदार का विवरण",
    "related_owner_details": "(4) पट्टेदार / उप-पट्टेदार",
    "crop_name": "(5) फसल का नाम",
    "crop_area": "(6) फसल क्षेत्रफल",
}

# Preferred column widths in pixels (applied only to columns that exist).
COLUMN_WIDTHS = {
    "Page": 64,
    "(1) क्रमांक": 104,
    "(2) क्षेत्रफल": 112,
    "(3) कब्जेदार का विवरण": 320,
    "(4) पट्टेदार / उप-पट्टेदार": 210,
    "(5) फसल का नाम": 150,
    "(6) फसल क्षेत्रफल": 140,
}

# Made-up sample data for the landing page illustration: no real owner or plot.
SAMPLE_ROWS = [
    ("101", "0.40", "रमा देवी", "गेहूँ"),
    ("102", "0.25", "मोहन लाल", "चना"),
    ("103", "0.75", "सीता बाई", "सोयाबीन"),
]
SAMPLE_HEAD = "<tr><th>क्रमांक</th><th>क्षेत्रफल</th><th>नाम</th><th>फसल</th></tr>"
SAMPLE_BODY = "".join(
    "<tr>" + "".join(f"<td>{value}</td>" for value in row) + "</tr>"
    for row in SAMPLE_ROWS
)

# ─────────────────────────────────────────────────────────────────────────────
# 2. Design system (CSS)
# ─────────────────────────────────────────────────────────────────────────────
BRAND_MARK = (
    "data:image/svg+xml;utf8,"
    "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
    "%3Crect width='32' height='32' rx='8' fill='%230F4C3A'/%3E"
    "%3Cpath d='M8 21.5 16 9l8 12.5' fill='none' stroke='%23fff' stroke-width='2.2' "
    "stroke-linecap='round' stroke-linejoin='round'/%3E"
    "%3Cpath d='M11.2 21.5h9.6M13.6 17h4.8' stroke='%23E9B872' stroke-width='2.2' "
    "stroke-linecap='round'/%3E%3C/svg%3E"
)

STYLE = """<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Inter+Tight:wght@500;600;700&family=Noto+Sans+Devanagari:wght@400;500;600&family=Kalam:wght@400;700&family=JetBrains+Mono:wght@500&display=swap');

:root {
  --ink: #0B1220;
  --ink-2: #27303F;
  --muted: #5F6878;
  --faint: #8A93A2;
  --line: #E4E7E2;
  --line-strong: #D3D8D1;
  --bg: #FAFAF7;
  --surface: #FFFFFF;
  --tint: #F3F5F1;
  --brand: #0F4C3A;
  --brand-600: #14614A;
  --brand-100: #DCEDE4;
  --brand-50: #EEF6F1;
  --gold: #B7791F;
  --gold-50: #FDF6E7;
  --gold-line: #F0DDB4;
  --red: #B42318;
  --red-50: #FEF3F2;
  --red-line: #F9CFCB;
  --paper: #F6EEDA;
  --radius: 14px;
  --radius-sm: 10px;
  --shadow-sm: 0 1px 2px rgba(11,18,32,.05);
  --shadow: 0 1px 2px rgba(11,18,32,.04), 0 8px 24px -12px rgba(11,18,32,.12);
  --shadow-lg: 0 2px 4px rgba(11,18,32,.04), 0 24px 56px -24px rgba(11,18,32,.22);
  --sans: 'Inter', 'Noto Sans Devanagari', system-ui, -apple-system, 'Segoe UI', sans-serif;
  --display: 'Inter Tight', 'Inter', 'Noto Sans Devanagari', system-ui, sans-serif;
  --mono: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace;
}

/* ── App shell ─────────────────────────────────────────────────────────── */
html, body, .stApp { background: var(--bg); }
.stApp, .stApp p, .stApp label, .stApp button, .stApp input { font-family: var(--sans); }
.stApp { color: var(--ink); -webkit-font-smoothing: antialiased; }
.stMainBlockContainer, .block-container {
  max-width: 1180px; padding: 5.5rem 2rem 0; }
[data-testid="stDecoration"], #MainMenu, footer { display: none !important; }

/* Top navigation bar */
[data-testid="stHeader"] {
  background: rgba(250,250,247,.86);
  -webkit-backdrop-filter: saturate(160%) blur(12px);
  backdrop-filter: saturate(160%) blur(12px);
  border-bottom: 1px solid var(--line);
  height: 3.75rem;
}
[data-testid="stHeader"]::before {
  content: "IntelliDigiLand";
  position: absolute; left: 2rem; top: 0; height: 100%;
  display: flex; align-items: center;
  padding-left: 40px;
  background: url("__BRAND_MARK__") left center / 28px 28px no-repeat;
  font: 700 1.02rem/1 var(--display); letter-spacing: -.01em; color: var(--ink);
  pointer-events: none; z-index: 2;
}
[data-testid="stToolbar"] { padding-left: 13.5rem; padding-right: 1.5rem; }
[data-testid="stTopNavLink"], [data-testid="stTopNavLinkContainer"] a {
  border-radius: 8px !important; padding: 6px 12px !important; transition: background .15s, color .15s; }
[data-testid="stTopNavLink"] span, [data-testid="stTopNavLink"] p {
  font: 500 .9rem var(--sans) !important; color: var(--muted) !important; }
[data-testid="stTopNavLink"]:hover { background: var(--tint) !important; }
[data-testid="stTopNavLink"]:hover span, [data-testid="stTopNavLink"]:hover p { color: var(--ink) !important; }
[data-testid="stTopNavLink"][aria-current="page"] { background: var(--brand-50) !important; }
[data-testid="stTopNavLink"][aria-current="page"] span,
[data-testid="stTopNavLink"][aria-current="page"] p { color: var(--brand) !important; font-weight: 600 !important; }
[data-testid="stTopNavLink"]:focus-visible { outline: 2px solid var(--brand); outline-offset: 2px; }

/* ── Buttons ───────────────────────────────────────────────────────────── */
.stButton button, .stDownloadButton button {
  border-radius: 10px; min-height: 44px; padding: 0 18px;
  font: 600 .92rem var(--sans); letter-spacing: -.005em;
  border: 1px solid var(--line-strong); background: var(--surface); color: var(--ink);
  box-shadow: var(--shadow-sm);
  transition: background .15s, border-color .15s, box-shadow .15s, transform .15s;
}
.stButton button p, .stDownloadButton button p { font: inherit; }
.stButton button:hover, .stDownloadButton button:hover {
  border-color: #B9C0B6; background: #FCFCFA; color: var(--ink); }
.stButton button:active, .stDownloadButton button:active { transform: translateY(1px); }
.stButton button:focus-visible, .stDownloadButton button:focus-visible {
  outline: 2px solid var(--brand); outline-offset: 2px; box-shadow: none; }
.stButton button[kind="primary"], .stDownloadButton button[kind="primary"] {
  background: var(--brand); border-color: var(--brand); color: #fff;
  box-shadow: 0 1px 0 rgba(255,255,255,.14) inset, 0 1px 2px rgba(15,76,58,.3),
              0 8px 20px -10px rgba(15,76,58,.55);
}
.stButton button[kind="primary"]:hover, .stDownloadButton button[kind="primary"]:hover {
  background: var(--brand-600); border-color: var(--brand-600); color: #fff; }
.stButton button:disabled, .stDownloadButton button:disabled { opacity: .55; box-shadow: none; }

/* ── Typography helpers ────────────────────────────────────────────────── */
.idl { font-family: var(--sans); color: var(--ink); }
.idl * { box-sizing: border-box; }
.idl h1, .idl h2, .idl h3, .idl p { margin: 0; padding: 0; }
.hi { font-family: 'Noto Sans Devanagari', var(--sans); }
.eyebrow { font: 500 .72rem/1 var(--mono); letter-spacing: .1em; text-transform: uppercase; color: var(--brand); }
.section { padding: 88px 0 0; }
.section-head { max-width: 640px; margin: 0 auto 40px; text-align: center; }
.section-head h2 { font: 600 clamp(1.6rem, 3vw, 2.25rem)/1.15 var(--display); letter-spacing: -.025em; margin-top: 14px; }
.section-head p { color: var(--muted); font-size: 1.02rem; line-height: 1.6; margin-top: 12px; }
.idl .ic { display: inline-block; width: 18px; height: 18px; flex: none; padding: 0; margin: 0;
  background-color: currentColor; -webkit-mask: var(--icon) center / contain no-repeat;
  mask: var(--icon) center / contain no-repeat; }

/* ── Hero ──────────────────────────────────────────────────────────────── */
.st-key-hero {
  position: relative; overflow: hidden; isolation: isolate;
  border: 1px solid var(--line); border-radius: 24px;
  background: linear-gradient(180deg, #FFFFFF 0%, #F4F7F3 100%);
  padding: clamp(40px, 6vw, 76px) clamp(18px, 4vw, 56px) clamp(28px, 4vw, 52px);
  box-shadow: var(--shadow);
}
.st-key-hero::before {  /* cadastral grid, fading out towards the edges */
  content: ""; position: absolute; inset: 0; z-index: -1;
  background-image: linear-gradient(var(--line) 1px, transparent 1px),
                    linear-gradient(90deg, var(--line) 1px, transparent 1px);
  background-size: 44px 44px;
  -webkit-mask-image: radial-gradient(ellipse 70% 60% at 50% 0%, #000 0%, transparent 75%);
  mask-image: radial-gradient(ellipse 70% 60% at 50% 0%, #000 0%, transparent 75%);
  opacity: .9;
}
.hero-copy { text-align: center; }
.pill { display: inline-flex; align-items: center; gap: 8px; padding: 6px 12px 6px 8px;
  border: 1px solid var(--line-strong); border-radius: 999px; background: rgba(255,255,255,.8);
  font: 500 .8rem var(--sans); color: var(--ink-2); box-shadow: var(--shadow-sm); }
.pill i { width: 8px; height: 8px; border-radius: 50%; background: var(--brand);
  box-shadow: 0 0 0 4px var(--brand-100); }
.hero-copy h1 { font: 700 clamp(2.2rem, 5.4vw, 4rem)/1.04 var(--display);
  letter-spacing: -.032em; max-width: 860px; margin: 22px auto 0; text-wrap: balance; }
.hero-copy h1 em { font-style: normal; color: var(--brand); }
.hero-copy .lead { max-width: 620px; margin: 20px auto 0; color: var(--muted);
  font-size: clamp(1rem, 1.4vw, 1.14rem); line-height: 1.65; text-wrap: pretty; }
.st-key-hero_cta, .st-key-closing_cta { max-width: 260px; margin: 12px auto 0; }
.st-key-hero_cta button, .st-key-closing_cta button { min-height: 50px; font-size: 1rem; }
.hero-meta { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px 22px;
  margin-top: 6px; color: var(--muted); font-size: .86rem; }
.hero-meta span { display: inline-flex; align-items: center; gap: 7px; }
.hero-meta .ic { width: 15px; height: 15px; color: var(--brand); }

/* Before / after comparison */
.compare { display: grid; grid-template-columns: 1fr auto 1.08fr; gap: 20px; align-items: center;
  max-width: 980px; margin: 44px auto 0; }
.doc { border-radius: 16px; min-width: 0; }
.doc-tag { display: flex; align-items: center; justify-content: space-between; gap: 10px;
  font: 500 .68rem/1 var(--mono); letter-spacing: .1em; text-transform: uppercase; margin-bottom: 14px; }
.doc table { width: 100%; border-collapse: collapse; margin: 0; }
.doc th, .doc td { text-align: left; }
.paper { position: relative; overflow: hidden; background: var(--paper); padding: 20px;
  font-family: 'Kalam', 'Noto Sans Devanagari', cursive; color: #1E2C63;
  border: 1px solid #E3D6B5; transform: rotate(-1.4deg);
  box-shadow: 0 1px 2px rgba(60,45,10,.08), 0 22px 44px -24px rgba(60,45,10,.4);
  background-image: repeating-linear-gradient(transparent 0 33px, rgba(120,95,40,.08) 33px 34px); }
.paper .doc-tag { color: #8A7748; }
.paper table { font-size: 1.06rem; }
.paper th, .paper td { border: 1.2px solid rgba(110,95,60,.6); padding: 7px 8px; }
.paper th { font-weight: 700; }
.flow { display: grid; justify-items: center; gap: 8px; color: var(--faint); }
.flow b { display: grid; place-items: center; width: 44px; height: 44px; border-radius: 12px;
  background: var(--brand); color: #fff; box-shadow: 0 10px 22px -10px rgba(15,76,58,.7); }
.flow small { font: 500 .64rem var(--mono); letter-spacing: .1em; text-transform: uppercase; }
.flow .ic { width: 20px; height: 20px; }
.digital { background: var(--surface); border: 1px solid var(--line); box-shadow: var(--shadow-lg); overflow: hidden; }
.digital .bar { display: flex; align-items: center; gap: 6px; padding: 11px 16px; border-bottom: 1px solid var(--line); background: #FCFCFA; }
.digital .bar i { width: 9px; height: 9px; border-radius: 50%; background: var(--line-strong); }
.digital .bar span { margin-left: 8px; font: 500 .74rem var(--sans); color: var(--muted); }
.digital .inner { padding: 16px 18px 14px; }
.digital .doc-tag { color: var(--faint); }
.chip { display: inline-flex; align-items: center; gap: 6px; padding: 4px 9px; border-radius: 999px;
  font: 600 .7rem/1.2 var(--sans); letter-spacing: 0; text-transform: none;
  background: var(--brand-50); color: var(--brand); border: 1px solid var(--brand-100); white-space: nowrap; }
.chip.neutral { background: var(--tint); color: var(--ink-2); border-color: var(--line); }
.chip.gold { background: var(--gold-50); color: #8A5A12; border-color: var(--gold-line); }
.chip .ic { width: 12px; height: 12px; }
.digital table { font: 400 .92rem 'Noto Sans Devanagari', var(--sans); }
.digital th { font: 600 .74rem 'Noto Sans Devanagari', var(--sans); color: var(--muted);
  padding: 8px 8px; border-bottom: 1px solid var(--line); background: var(--tint); }
.digital th:first-child { border-radius: 8px 0 0 8px; } .digital th:last-child { border-radius: 0 8px 8px 0; }
.digital td { padding: 10px 8px; border-bottom: 1px solid var(--line); color: var(--ink); }
.digital tr:last-child td { border-bottom: 0; }
.digital .foot { display: flex; justify-content: space-between; align-items: center; gap: 8px;
  margin-top: 10px; padding-top: 10px; border-top: 1px solid var(--line); font-size: .76rem; color: var(--muted); }
.fineprint { text-align: center; color: var(--faint); font-size: .8rem; margin-top: 22px; }

/* Fact strip */
.facts { display: grid; grid-template-columns: repeat(4, 1fr); margin-top: 28px;
  border: 1px solid var(--line); border-radius: var(--radius); background: var(--surface); box-shadow: var(--shadow-sm); }
.fact { padding: 20px 22px; border-left: 1px solid var(--line); }
.fact:first-child { border-left: 0; }
.fact b { display: block; font: 600 1.02rem var(--display); letter-spacing: -.01em; }
.fact span { display: block; margin-top: 4px; color: var(--muted); font-size: .86rem; line-height: 1.45; }

/* Steps */
.steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; counter-reset: step; }
.step { position: relative; padding: 26px 24px 24px; border: 1px solid var(--line); border-radius: var(--radius);
  background: var(--surface); box-shadow: var(--shadow-sm); transition: border-color .2s, box-shadow .2s, transform .2s; }
.step:hover { border-color: var(--line-strong); box-shadow: var(--shadow); transform: translateY(-2px); }
.step .n { font: 500 .72rem var(--mono); letter-spacing: .1em; color: var(--faint); }
.step .ico, .cap .ico { display: grid; place-items: center; width: 40px; height: 40px; border-radius: 10px;
  background: var(--brand-50); color: var(--brand); border: 1px solid var(--brand-100); }
.step .top { display: flex; justify-content: space-between; align-items: center; }
.step h3, .cap h3 { font: 600 1.06rem var(--display); letter-spacing: -.01em; margin-top: 18px; }
.step p, .cap p { color: var(--muted); font-size: .93rem; line-height: 1.6; margin-top: 8px; }

/* Capabilities */
.caps { display: grid; grid-template-columns: repeat(3, 1fr); border: 1px solid var(--line);
  border-radius: 18px; background: var(--surface); overflow: hidden; box-shadow: var(--shadow-sm); }
.cap { padding: 28px 26px; border-right: 1px solid var(--line); border-bottom: 1px solid var(--line); transition: background .2s; }
.cap:hover { background: #FCFDFB; }
.cap:nth-child(3n) { border-right: 0; } .cap:nth-last-child(-n+3) { border-bottom: 0; }

/* Fields band */
.band { display: grid; grid-template-columns: 1fr 1.15fr; gap: 40px; align-items: center;
  padding: clamp(26px, 4vw, 44px); border-radius: 20px; background: var(--ink); color: #fff; }
.band .eyebrow { color: #8FD3B4; }
.band h2 { font: 600 clamp(1.45rem, 2.6vw, 2rem)/1.18 var(--display); letter-spacing: -.025em; margin-top: 14px; }
.band p { color: #B6BEC9; line-height: 1.65; margin-top: 12px; font-size: .98rem; }
.fields { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
.field { display: flex; align-items: center; gap: 12px; padding: 13px 14px; border-radius: 12px;
  background: rgba(255,255,255,.06); border: 1px solid rgba(255,255,255,.1); }
.field i { font: 500 .72rem var(--mono); font-style: normal; color: #8FD3B4; }
.field b { font: 500 .95rem 'Noto Sans Devanagari', var(--sans); }
.field span { display: block; font-size: .76rem; color: #9AA3AF; margin-top: 1px; }

/* Closing call to action */
.closing { text-align: center; padding: 88px 0 0; }
.closing h2 { font: 600 clamp(1.6rem, 3vw, 2.25rem)/1.15 var(--display); letter-spacing: -.025em; }
.closing p { color: var(--muted); margin-top: 12px; font-size: 1.02rem; }

/* Footer */
.footer { margin-top: 96px; padding: 40px 0 36px; border-top: 1px solid var(--line);
  display: grid; grid-template-columns: 1.6fr 1fr 1fr 1.2fr; gap: 32px; font-size: .88rem; }
.footer .brand { display: flex; align-items: center; gap: 10px; font: 700 1rem var(--display); }
.footer .brand img { width: 26px; height: 26px; }
.footer p { color: var(--muted); line-height: 1.6; margin-top: 12px; max-width: 320px; }
.footer h4 { font: 500 .7rem var(--mono); letter-spacing: .1em; text-transform: uppercase; color: var(--faint); margin: 4px 0 12px; }
.footer ul { list-style: none; margin: 0; padding: 0; } .footer li { color: var(--ink-2); margin: 0 0 8px; padding: 0; }
.footer-base { display: flex; flex-wrap: wrap; gap: 8px; justify-content: space-between;
  padding: 18px 0 40px; border-top: 1px solid var(--line); color: var(--faint); font-size: .8rem; }

/* ── Workspace ─────────────────────────────────────────────────────────── */
.page-head { display: flex; flex-wrap: wrap; align-items: flex-end; justify-content: space-between; gap: 20px; margin-bottom: 8px; }
.page-head h1 { font: 700 clamp(1.7rem, 3vw, 2.2rem)/1.1 var(--display); letter-spacing: -.03em; margin-top: 12px; }
.page-head p { color: var(--muted); margin-top: 8px; font-size: .98rem; max-width: 560px; line-height: 1.55; }
.stepper { display: flex; align-items: center; gap: 10px; padding: 6px; border: 1px solid var(--line);
  border-radius: 999px; background: var(--surface); box-shadow: var(--shadow-sm); }
.stepper div { display: flex; align-items: center; gap: 8px; padding: 6px 12px 6px 6px; border-radius: 999px;
  font: 500 .82rem var(--sans); color: var(--faint); white-space: nowrap; }
.stepper div b { display: grid; place-items: center; width: 22px; height: 22px; border-radius: 50%;
  background: var(--tint); border: 1px solid var(--line); font: 600 .7rem var(--sans); color: var(--muted); }
.stepper div.on { background: var(--brand-50); color: var(--brand); font-weight: 600; }
.stepper div.on b { background: var(--brand); border-color: var(--brand); color: #fff; }
.stepper div.done { color: var(--ink-2); }
.stepper div.done b { background: var(--brand-100); border-color: var(--brand-100); color: var(--brand); }
.stepper div.done .ic { width: 12px; height: 12px; }

.card-title { display: flex; align-items: center; gap: 10px; font: 600 1rem var(--display); letter-spacing: -.01em; }
.card-title .ic { color: var(--brand); }
.card-sub { color: var(--muted); font-size: .88rem; margin-top: 4px; line-height: 1.5; }

/* Bordered Streamlit containers become cards */
[data-testid="stVerticalBlockBorderWrapper"]:has(> div > [data-testid="stVerticalBlock"]),
.st-key-upload_card, .st-key-guide_card, .st-key-review_card {
  border-radius: var(--radius) !important; }
.st-key-upload_card, .st-key-guide_card, .st-key-review_card {
  background: var(--surface); border: 1px solid var(--line) !important; box-shadow: var(--shadow-sm);
  padding: 22px 22px 22px; }
.st-key-guide_card { background: #FCFCFA; height: 100%; }

/* Upload drop zone */
[data-testid="stFileUploader"] label { display: none; }
[data-testid="stFileUploaderDropzone"] {
  border: 1.5px dashed #BFC8BD; border-radius: 14px; background: var(--brand-50);
  background: linear-gradient(180deg, #F7FAF7, #F1F6F2);
  padding: 34px 22px; min-height: 170px; flex-direction: column; justify-content: center; gap: 14px;
  transition: border-color .2s, background .2s, box-shadow .2s; }
[data-testid="stFileUploaderDropzone"]:hover, [data-testid="stFileUploaderDropzone"]:focus-within {
  border-color: var(--brand); background: var(--brand-50); box-shadow: 0 0 0 4px rgba(15,76,58,.07); }
[data-testid="stFileUploaderDropzoneInstructions"] { flex-direction: column; text-align: center; gap: 8px; margin: 0; align-items: center; }
[data-testid="stFileUploaderDropzoneInstructions"] svg { color: var(--brand); }
[data-testid="stFileUploaderDropzone"] button {
  border-radius: 10px; min-height: 40px; padding: 0 16px; font: 600 .88rem var(--sans);
  background: var(--surface); border: 1px solid var(--line-strong); color: var(--ink); box-shadow: var(--shadow-sm); }
[data-testid="stFileUploaderDropzone"] button:hover { border-color: var(--brand); color: var(--brand); }
.has-file-marker { display: none; }
/* Once a file is chosen the app shows its own file card instead of the drop zone. */
.st-key-upload_card:has(.has-file-marker) [data-testid="stElementContainer"]:has([data-testid="stFileUploader"]),
.st-key-upload_card:has(.has-file-marker) [data-testid="stFileUploader"] { display: none; }

.formats { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 2px; }
.formats span { font: 500 .7rem var(--mono); letter-spacing: .06em; padding: 4px 8px; border-radius: 6px;
  background: var(--tint); border: 1px solid var(--line); color: var(--ink-2); }
.formats em { font-style: normal; color: var(--faint); font-size: .8rem; align-self: center; margin-left: 4px; }

.filecard { display: flex; align-items: center; gap: 14px; padding: 14px 16px; border-radius: 12px;
  border: 1px solid var(--line); background: var(--surface); box-shadow: var(--shadow-sm); min-width: 0; }
.filecard .badge { display: grid; place-items: center; flex: none; width: 44px; height: 52px; border-radius: 8px;
  background: var(--ink); color: #fff; font: 500 .66rem var(--mono); letter-spacing: .06em; }
.filecard .meta { min-width: 0; flex: 1; }
.filecard .name { font: 600 .95rem var(--sans); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.filecard .info { display: flex; flex-wrap: wrap; gap: 4px 12px; color: var(--muted); font-size: .82rem; margin-top: 3px; }
.filecard .info b { color: var(--ink-2); font-weight: 500; }

.tips { list-style: none; margin: 14px 0 0; padding: 0; display: grid; gap: 12px; }
.tips li { display: flex; gap: 10px; margin: 0; padding: 0; color: var(--ink-2); font-size: .9rem; line-height: 1.5; }
.tips .ic { color: var(--brand); margin-top: 2px; width: 16px; height: 16px; }

/* Processing state */
.processing { display: grid; grid-template-columns: auto 1fr; gap: 20px; align-items: start;
  padding: 24px; border-radius: var(--radius); border: 1px solid var(--brand-100);
  background: linear-gradient(180deg, #FFFFFF, var(--brand-50)); box-shadow: var(--shadow); }
.orb { position: relative; width: 48px; height: 48px; border-radius: 14px; background: var(--brand); color: #fff; display: grid; place-items: center; }
.orb::after { content: ""; position: absolute; inset: -6px; border-radius: 18px; border: 2px solid var(--brand); opacity: .35; }
.processing h3 { font: 600 1.08rem var(--display); letter-spacing: -.01em; }
.processing p { color: var(--muted); font-size: .92rem; margin-top: 4px; line-height: 1.55; }
.track { height: 4px; border-radius: 4px; background: var(--brand-100); overflow: hidden; margin: 16px 0 14px; }
.track i { display: block; width: 38%; height: 100%; border-radius: 4px; background: var(--brand); }
.stages { display: grid; gap: 9px; }
.stage { display: flex; align-items: center; gap: 10px; font-size: .9rem; color: var(--faint); }
.stage b { display: grid; place-items: center; width: 18px; height: 18px; border-radius: 50%; border: 1.5px solid var(--line-strong); flex: none; }
.stage.done { color: var(--ink-2); } .stage.done b { background: var(--brand); border-color: var(--brand); color: #fff; }
.stage.done .ic { width: 10px; height: 10px; }
.stage.on { color: var(--ink); font-weight: 500; }
.stage.on b { border-color: var(--brand); border-top-color: transparent; }
.elapsed { font: 500 .8rem var(--mono); color: var(--muted); margin-top: -4px; }

/* Notices */
.notice { display: flex; gap: 12px; padding: 14px 16px; border-radius: 12px; font-size: .92rem; line-height: 1.55;
  border: 1px solid var(--line); background: var(--surface); color: var(--ink-2); }
.notice .ic { margin-top: 2px; }
.notice b { color: var(--ink); font-weight: 600; }
.notice ul { margin: 6px 0 0; padding-left: 18px; } .notice li { margin: 2px 0; padding: 0; }
.notice.info { background: #F5F8FB; border-color: #DCE5EE; } .notice.info .ic { color: #35618E; }
.notice.warn { background: var(--gold-50); border-color: var(--gold-line); } .notice.warn .ic { color: var(--gold); }
.notice.error { background: var(--red-50); border-color: var(--red-line); } .notice.error .ic { color: var(--red); }
.notice.ok { background: var(--brand-50); border-color: var(--brand-100); } .notice.ok .ic { color: var(--brand); }
.notice .hint { display: block; color: var(--muted); font-size: .86rem; margin-top: 4px; }
.notice code { font: 500 .8rem var(--mono); background: rgba(11,18,32,.06); padding: 1px 6px; border-radius: 5px; color: var(--ink); }
.notice .scroll { max-height: 180px; overflow-y: auto; }

/* Results */
.result-head { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 12px; margin: 34px 0 16px; }
.result-head h2 { font: 600 1.4rem var(--display); letter-spacing: -.02em; }
.stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px; }
.stat { padding: 18px 20px; border-radius: var(--radius); border: 1px solid var(--line); background: var(--surface); box-shadow: var(--shadow-sm); }
.stat span { display: flex; align-items: center; gap: 8px; color: var(--muted); font-size: .82rem; font-weight: 500; }
.stat span .ic { width: 15px; height: 15px; color: var(--faint); }
.stat b { display: block; font: 600 1.9rem/1.1 var(--display); letter-spacing: -.03em; margin-top: 10px; font-variant-numeric: tabular-nums; }
.stat small { display: block; color: var(--faint); font-size: .78rem; margin-top: 4px; }
.stat.flag b { color: var(--gold); }
.locs { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.loc { border-radius: var(--radius); border: 1px solid var(--line); background: var(--surface); box-shadow: var(--shadow-sm); overflow: hidden; }
.loc header { display: flex; align-items: center; justify-content: space-between; gap: 10px; padding: 16px 20px; border-bottom: 1px solid var(--line); background: #FCFCFA; }
.loc header div { display: flex; align-items: center; gap: 10px; font: 600 .98rem var(--display); }
.loc header .ic { color: var(--brand); }
.loc dl { margin: 0; padding: 6px 20px 10px; }
.loc .row { display: grid; grid-template-columns: 130px 1fr; gap: 12px; padding: 11px 0; border-bottom: 1px dashed var(--line); }
.loc .row:last-child { border-bottom: 0; }
.loc dt { color: var(--muted); font-size: .86rem; font-weight: 400; }
.loc dd { margin: 0; font: 500 .96rem 'Noto Sans Devanagari', var(--sans); color: var(--ink); overflow-wrap: anywhere; }
.loc dd.none { color: var(--faint); font-weight: 400; font-style: italic; font-family: var(--sans); }
.loc .empty { padding: 18px 20px; color: var(--faint); font-size: .9rem; }

/* Tabs */
.stTabs [role="tablist"] { gap: 4px; padding: 4px; background: var(--tint); border: 1px solid var(--line) !important;
  border-radius: 12px; width: fit-content; max-width: 100%; box-shadow: none !important; overflow-x: auto; }
.stTabs [role="tab"] { height: 38px; padding: 0 16px; border-radius: 9px; color: var(--muted); border: 0 !important;
  display: flex; align-items: center; cursor: pointer; transition: background .15s, color .15s; }
.stTabs [role="tab"] p { font: 500 .9rem var(--sans); color: inherit; white-space: nowrap; }
.stTabs [role="tab"]:hover { color: var(--ink); }
.stTabs [role="tab"][aria-selected="true"] { background: var(--surface); color: var(--ink);
  box-shadow: 0 1px 2px rgba(11,18,32,.08), 0 0 0 1px var(--line); }
.stTabs [role="tab"][aria-selected="true"] p { font-weight: 600; }
.stTabs [role="tab"][aria-selected="true"] p span[role="img"] { color: var(--brand); }
.stTabs [role="tab"]:focus-visible { outline: 2px solid var(--brand); outline-offset: 1px; }
.stTabs .react-aria-SelectionIndicator, .stTabs [data-baseweb="tab-highlight"],
.stTabs [data-baseweb="tab-border"] { display: none !important; }
.stTabs [role="tabpanel"] { padding-top: 18px; }

.toolbar { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; }
.toolbar h3 { font: 600 1.02rem var(--display); letter-spacing: -.01em; margin-right: 4px; }
.legend { display: flex; flex-wrap: wrap; gap: 6px 18px; color: var(--muted); font-size: .82rem; margin-top: 2px; }
.legend span { display: inline-flex; align-items: center; gap: 7px; }
.legend i { width: 12px; height: 12px; border-radius: 3px; border: 1px solid var(--line-strong); background: #fff; }
.legend i.c { background: #FCEFC9; border-color: #E9C46A; }
[data-testid="stDataFrame"], [data-testid="stDataEditor"] { border-radius: 12px; overflow: hidden;
  border: 1px solid var(--line); box-shadow: var(--shadow-sm); }
[data-testid="stExpander"] details { border-radius: 12px; border-color: var(--line); background: var(--surface); }
[data-testid="stExpander"] summary p { font: 600 .9rem var(--sans); }
[data-testid="stImage"] img { border-radius: 12px; border: 1px solid var(--line); }

.empty-state { text-align: center; padding: 44px 20px; border: 1px dashed var(--line-strong); border-radius: var(--radius); background: #FCFCFA; }
.empty-state .ico { display: inline-grid; place-items: center; width: 44px; height: 44px; border-radius: 12px;
  background: var(--tint); border: 1px solid var(--line); color: var(--muted); }
.empty-state h3 { font: 600 1rem var(--display); margin-top: 14px; }
.empty-state p { color: var(--muted); font-size: .9rem; margin: 6px auto 0; max-width: 420px; line-height: 1.55; }

/* ── Responsive ────────────────────────────────────────────────────────── */
@media (max-width: 900px) {
  .caps { grid-template-columns: 1fr 1fr; }
  .cap:nth-child(3n) { border-right: 1px solid var(--line); } .cap:nth-child(2n) { border-right: 0; }
  .cap:nth-last-child(-n+3) { border-bottom: 1px solid var(--line); } .cap:nth-last-child(-n+2) { border-bottom: 0; }
  .band { grid-template-columns: 1fr; gap: 24px; }
  .footer { grid-template-columns: 1fr 1fr; }
  .stats, .facts { grid-template-columns: 1fr 1fr; }
  .fact:nth-child(3) { border-left: 0; } .fact:nth-child(n+3) { border-top: 1px solid var(--line); }
}
@media (max-width: 760px) {
  .stMainBlockContainer, .block-container { padding-left: 1rem; padding-right: 1rem; }
  [data-testid="stHeader"]::before { left: 1rem; }
  [data-testid="stToolbar"] { padding-left: 12.5rem; }
  .section, .closing { padding-top: 64px; }
  .compare { grid-template-columns: 1fr; gap: 14px; }
  .flow { grid-auto-flow: column; justify-content: center; align-items: center; }
  .flow b { transform: rotate(90deg); }
  .steps, .locs { grid-template-columns: 1fr; }
  .stepper { width: 100%; overflow-x: auto; }
  .loc .row { grid-template-columns: 105px 1fr; }
  .stButton button, .stDownloadButton button { width: 100%; }
}
@media (max-width: 560px) {
  [data-testid="stHeader"]::before { content: ""; padding-left: 28px; }
  [data-testid="stToolbar"] { padding-left: 3.6rem; }
  .caps, .fields, .footer, .facts { grid-template-columns: 1fr; }
  .stat { padding: 16px; } .stat b { font-size: 1.6rem; }
  .cap { border-right: 0 !important; border-bottom: 1px solid var(--line) !important; }
  .cap:last-child { border-bottom: 0 !important; }
  .fact { border-left: 0; border-top: 1px solid var(--line); } .fact:first-child { border-top: 0; }
  .processing { grid-template-columns: 1fr; }
  .stepper div span { display: none; } .stepper div.on span { display: inline; }
}

/* ── Motion (only when the user has not asked for reduced motion) ──────── */
@media (prefers-reduced-motion: no-preference) {
  .hero-copy > * { animation: rise .6s cubic-bezier(.2,.7,.2,1) both; }
  .hero-copy > *:nth-child(2) { animation-delay: .06s; } .hero-copy > *:nth-child(3) { animation-delay: .12s; }
  .paper::after { content: ""; position: absolute; left: 0; right: 0; top: -70px; height: 70px;
    background: linear-gradient(transparent, rgba(15,76,58,.16)); border-bottom: 2px solid var(--brand);
    animation: scan 4.5s ease-in-out infinite; }
  .digital tbody tr { animation: rise .5s ease both; }
  .digital tbody tr:nth-child(1) { animation-delay: .25s; } .digital tbody tr:nth-child(2) { animation-delay: .4s; }
  .digital tbody tr:nth-child(3) { animation-delay: .55s; }
  .track i { animation: slide 1.6s ease-in-out infinite; }
  .orb::after { animation: pulse 1.8s ease-out infinite; }
  .stage.on b { animation: spin .9s linear infinite; }
  .result-head, .stats, .locs { animation: rise .45s ease both; }
}
@keyframes rise { from { opacity: 0; transform: translateY(12px); } to { opacity: 1; transform: none; } }
@keyframes scan { 0% { top: -70px; } 80%, 100% { top: 100%; } }
@keyframes slide { 0% { transform: translateX(-110%); } 100% { transform: translateX(290%); } }
@keyframes pulse { 0% { opacity: .45; transform: scale(.92); } 100% { opacity: 0; transform: scale(1.25); } }
@keyframes spin { to { transform: rotate(360deg); } }
__ICON_RULES__
</style>"""

# Styles for the digital copy. They are embedded in the downloaded HTML file too,
# so they must stay self-contained (no dependency on the app's own styles).
COPY_STYLE = """<style>
.copy { overflow-x: auto; background: white; color: black; padding: 18px; margin: 0 0 16px;
        border: 1px solid #e4e7e2; border-radius: 12px;
        font-family: 'Noto Sans Devanagari', 'Nirmala UI', 'Mangal', 'Inter', system-ui, sans-serif; }
.copy table { border-collapse: collapse; width: 100%; min-width: 900px; font-size: 13px; }
.copy th, .copy td { border: 1px solid black; padding: 5px 6px; vertical-align: top; }
.copy th { background: #f3f5f1; }
</style>"""

# ─────────────────────────────────────────────────────────────────────────────
# 3. Small HTML helpers
# ─────────────────────────────────────────────────────────────────────────────
ICONS = {
    "upload": '<path d="M12 16V4m0 0-4 4m4-4 4 4"/><path d="M4 16v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2"/>',
    "scan": '<path d="M4 8V6a2 2 0 0 1 2-2h2M16 4h2a2 2 0 0 1 2 2v2M20 16v2a2 2 0 0 1-2 2h-2M8 20H6a2 2 0 0 1-2-2v-2M4 12h16"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "check-circle": '<circle cx="12" cy="12" r="9"/><path d="m8.5 12.5 2.5 2.5 4.5-5"/>',
    "edit": '<path d="M4 20h4L19 9a2.1 2.1 0 0 0-3-3L5 17z"/><path d="m14.5 7.5 3 3"/>',
    "table": '<rect x="3.5" y="4.5" width="17" height="15" rx="2"/><path d="M3.5 10h17M3.5 15h17M9.5 4.5v15"/>',
    "pin": '<path d="M12 21s7-6.1 7-11.5a7 7 0 0 0-14 0C5 14.9 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "book": '<path d="M5 4.5h11a3 3 0 0 1 3 3v12H8a3 3 0 0 1-3-3z"/><path d="M5 16.5a3 3 0 0 1 3-3h11"/>',
    "file": '<path d="M7 3.5h7l4.5 4.5V19a1.5 1.5 0 0 1-1.5 1.5H7A1.5 1.5 0 0 1 5.5 19V5A1.5 1.5 0 0 1 7 3.5z"/><path d="M14 3.5V8h4.5M9 13h6M9 16.5h6"/>',
    "download": '<path d="M12 4v12m0 0-4-4m4 4 4-4"/><path d="M4 16v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2"/>',
    "languages": '<path d="M4 6h9M8.5 4v2c0 4-2 7-5 8.5M6 10c1 2 3 3.6 6 4.5"/><path d="m13 20 4-9 4 9M14.5 17h5"/>',
    "shield": '<path d="M12 3.5 5 6v5.5c0 4.2 2.9 7.4 7 9 4.1-1.6 7-4.8 7-9V6z"/><path d="m9 12 2.2 2.2L15 10.5"/>',
    "info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/>',
    "alert": '<path d="M12 4 2.8 19.5h18.4z"/><path d="M12 10v4.5M12 17.2h.01"/>',
    "x-circle": '<circle cx="12" cy="12" r="9"/><path d="m9 9 6 6m0-6-6 6"/>',
    "arrow": '<path d="M5 12h14m0 0-5-5m5 5-5 5"/>',
    "sparkle": '<path d="M12 4l1.8 4.7L18.5 10.5l-4.7 1.8L12 17l-1.8-4.7L5.5 10.5l4.7-1.8z"/><path d="M18.5 4v3M20 5.5h-3M6 17v3M7.5 18.5h-3"/>',
    "layers": '<path d="m12 4 8.5 4.5L12 13 3.5 8.5z"/><path d="m3.5 12.5 8.5 4.5 8.5-4.5M3.5 16.5 12 21l8.5-4.5"/>',
    "image": '<rect x="3.5" y="4.5" width="17" height="15" rx="2"/><circle cx="9" cy="10" r="1.6"/><path d="m4 17 5-4.5 3.5 3 3-2.5 5 4"/>',
    "empty": '<path d="M4 13.5 6.5 6h11l2.5 7.5V18a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 18z"/><path d="M4 13.5h4.5l1 2.5h5l1-2.5H20"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7.5V12l3 2"/>',
}


def _icon_rule(name: str, shapes: str) -> str:
    """One CSS rule that exposes an icon as a mask image (works inside st.html)."""
    svg = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' "
           "stroke-width='1.9' stroke-linecap='round' stroke-linejoin='round'>"
           + shapes.replace('"', "'") + "</svg>")
    encoded = svg.replace("<", "%3C").replace(">", "%3E").replace("#", "%23")
    return f'.ic-{name} {{ --icon: url("data:image/svg+xml;utf8,{encoded}"); }}'


STYLE = (STYLE.replace("__BRAND_MARK__", BRAND_MARK)
              .replace("__ICON_RULES__", "\n".join(_icon_rule(*item) for item in ICONS.items())))


def icon(name: str) -> str:
    """Icon element; the shape comes from a CSS mask and inherits the text colour."""
    return f'<span class="ic ic-{name}" aria-hidden="true"></span>'


def esc(value) -> str:
    """Escape any value that comes from the user or the API before it enters HTML."""
    return html.escape("" if value is None else str(value))


def notice(kind: str, body: str) -> str:
    """A calm inline message. kind: info | warn | error | ok. ``body`` is trusted HTML."""
    glyph = {"info": "info", "warn": "alert", "error": "x-circle", "ok": "check-circle"}[kind]
    return f'<div class="idl"><div class="notice {kind}" role="status">{icon(glyph)}<div>{body}</div></div></div>'


def empty_state(glyph: str, title: str, text: str) -> str:
    return (f'<div class="idl"><div class="empty-state"><span class="ico">{icon(glyph)}</span>'
            f'<h3>{title}</h3><p>{text}</p></div></div>')


def format_size(size: int) -> str:
    for unit in ("B", "KB", "MB"):
        if size < 1024:
            return f"{size:.0f} {unit}" if unit == "B" else f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} GB"


# ─────────────────────────────────────────────────────────────────────────────
# 4. Shared layout
# ─────────────────────────────────────────────────────────────────────────────
def footer():
    st.html(f"""<div class="idl">
      <div class="footer">
        <div>
          <div class="brand"><img src="{BRAND_MARK}" alt="">IntelliDigiLand</div>
          <p>AI-powered land record digitization. Turns handwritten Hindi land
          registers into structured, reviewable digital records.</p>
        </div>
        <div><h4>Product</h4><ul>
          <li>Record conversion</li><li>Review and correction</li><li>CSV and HTML export</li></ul></div>
        <div><h4>Supported input</h4><ul>
          <li>PDF documents</li><li>JPG / JPEG images</li><li>PNG images</li></ul></div>
        <div><h4>Important</h4><ul>
          <li style="color:var(--muted);line-height:1.55">Output is an OCR reading for
          assistance only. It is not a certified land record. Verify every value
          against the original document.</li></ul></div>
      </div>
      <div class="footer-base"><span>IntelliDigiLand · AI-Powered Land Record Digitization System</span>
        <span>Powered by Surya OCR</span></div>
    </div>""")


# ─────────────────────────────────────────────────────────────────────────────
# 5. Home page
# ─────────────────────────────────────────────────────────────────────────────
def home():
    st.html(STYLE)

    with st.container(key="hero"):
        st.html("""<div class="idl hero-copy">
          <span class="pill"><i></i>AI-powered land record digitization</span>
          <h1>Handwritten land records, turned into <em>structured digital data</em></h1>
          <p class="lead">IntelliDigiLand reads scanned Hindi land registers, extracts every
          plot, holder and crop into a clean table, and lets your team verify each
          value before it is downloaded.</p></div>""")
        with st.container(key="hero_cta"):
            if st.button("Start digitizing", type="primary", width="stretch",
                         icon=":material/arrow_forward:", key="cta_top"):
                st.switch_page(convert_page)
        st.html(f"""<div class="idl">
          <div class="hero-meta">
            <span>{icon("check")}PDF, JPG, JPEG and PNG</span>
            <span>{icon("check")}Hindi (Devanagari) text</span>
            <span>{icon("check")}Human review before export</span>
          </div>
          <div class="compare" role="img" aria-label="A handwritten register page turned into a digital table">
            <div class="doc paper">
              <div class="doc-tag"><span>Handwritten register</span><span>Scan</span></div>
              <table>{SAMPLE_HEAD}{SAMPLE_BODY}</table>
            </div>
            <div class="flow"><b>{icon("arrow")}</b><small>AI OCR</small></div>
            <div class="doc digital">
              <div class="bar"><i></i><i></i><i></i><span>land_records.csv</span></div>
              <div class="inner">
                <div class="doc-tag"><span>Digital record</span>
                  <span class="chip">{icon("edit")}Editable</span></div>
                <table><thead>{SAMPLE_HEAD}</thead><tbody>{SAMPLE_BODY}</tbody></table>
                <div class="foot"><span>3 records extracted</span><span>Ready for review</span></div>
              </div>
            </div>
          </div>
          <p class="fineprint">Illustration with made-up data, not a real result.</p>
        </div>""")

    st.html(f"""<div class="idl">
      <div class="facts">
        <div class="fact"><b>Built for Hindi registers</b><span>Reads Devanagari text and the table layout of the page.</span></div>
        <div class="fact"><b>Six structured fields</b><span>From serial number to crop area, one row per entry.</span></div>
        <div class="fact"><b>Review before export</b><span>Every value stays editable until you download it.</span></div>
        <div class="fact"><b>Open formats</b><span>CSV for spreadsheets, HTML for a page-like copy.</span></div>
      </div>

      <div class="section">
        <div class="section-head"><span class="eyebrow">How it works</span>
          <h2>Three steps from paper to a usable record</h2>
          <p>No setup and no training. Upload a page and the system does the reading; you do the checking.</p></div>
        <div class="steps">
          <div class="step"><div class="top"><span class="ico">{icon("upload")}</span><span class="n">STEP 01</span></div>
            <h3>Upload the document</h3>
            <p>Add a clear, flat photo, a scan or a PDF of the land record page.</p></div>
          <div class="step"><div class="top"><span class="ico">{icon("scan")}</span><span class="n">STEP 02</span></div>
            <h3>AI extracts the records</h3>
            <p>The Surya OCR model reads the handwriting and rebuilds the table, row by row.</p></div>
          <div class="step"><div class="top"><span class="ico">{icon("check-circle")}</span><span class="n">STEP 03</span></div>
            <h3>Review, correct and download</h3>
            <p>Compare with the original, fix any misread value and export the corrected records.</p></div>
        </div>
      </div>

      <div class="section">
        <div class="section-head"><span class="eyebrow">Capabilities</span>
          <h2>Everything needed to digitize a register page</h2>
          <p>Focused tools for the people who maintain land records, with nothing extra in the way.</p></div>
        <div class="caps">
          <div class="cap"><span class="ico">{icon("languages")}</span><h3>Hindi handwriting recognition</h3>
            <p>Reads handwritten Devanagari names, numbers and crop entries from scanned register pages.</p></div>
          <div class="cap"><span class="ico">{icon("table")}</span><h3>Structured record table</h3>
            <p>Each entry becomes one row with the same numbered columns as the paper register.</p></div>
          <div class="cap"><span class="ico">{icon("pin")}</span><h3>Location details</h3>
            <p>Shows the current location and the location written on the record, side by side.</p></div>
          <div class="cap"><span class="ico">{icon("edit")}</span><h3>Review and correction</h3>
            <p>Edit any cell in place. Corrections are tracked against the original OCR reading.</p></div>
          <div class="cap"><span class="ico">{icon("layers")}</span><h3>Digital page copy</h3>
            <p>A page-like HTML copy of the OCR reading that you can keep or share for reference.</p></div>
          <div class="cap"><span class="ico">{icon("download")}</span><h3>Clean exports</h3>
            <p>Download the corrected table as CSV that opens correctly in Excel, Hindi text included.</p></div>
        </div>
      </div>

      <div class="section">
        <div class="band">
          <div><span class="eyebrow">What gets extracted</span>
            <h2>The columns of the register, kept in their original order</h2>
            <p>Headings stay in Hindi exactly as they appear on the record, so the digital
            table reads the same way as the page in front of you.</p></div>
          <div class="fields">
            <div class="field"><i>01</i><div><b>क्रमांक</b><span>Serial number</span></div></div>
            <div class="field"><i>02</i><div><b>क्षेत्रफल</b><span>Plot area</span></div></div>
            <div class="field"><i>03</i><div><b>कब्जेदार का विवरण</b><span>Occupant details</span></div></div>
            <div class="field"><i>04</i><div><b>पट्टेदार / उप-पट्टेदार</b><span>Lessee / sub-lessee</span></div></div>
            <div class="field"><i>05</i><div><b>फसल का नाम</b><span>Crop name</span></div></div>
            <div class="field"><i>06</i><div><b>फसल क्षेत्रफल</b><span>Crop area</span></div></div>
          </div>
        </div>
      </div>

      <div class="section" style="padding-top:28px">
        <div class="notice warn">{icon("shield")}<div><b>Accuracy notice.</b> Handwritten text and
        numbers can be misread. Check every value against the original document.
        The output is not a certified land record.</div></div>
      </div>

      <div class="closing"><h2>Ready to digitize your first record?</h2>
        <p>Upload a page and review the extracted table in the workspace.</p></div>
    </div>""")
    with st.container(key="closing_cta"):
        if st.button("Convert a record", type="primary", width="stretch",
                     icon=":material/arrow_forward:", key="cta_bottom"):
            st.switch_page(convert_page)

    footer()


# ─────────────────────────────────────────────────────────────────────────────
# 6. Convert page
# ─────────────────────────────────────────────────────────────────────────────
def page_header(step: int):
    """Title plus a three-step progress indicator (1 upload, 2 extract, 3 review)."""
    labels = ["Upload", "Extract", "Review"]
    parts = []
    for number, label in enumerate(labels, start=1):
        state = "done" if number < step else "on" if number == step else ""
        mark = icon("check") if number < step else str(number)
        parts.append(f'<div class="{state}"><b>{mark}</b><span>{label}</span></div>')
    st.html(f"""<div class="idl"><div class="page-head">
      <div><span class="eyebrow">Conversion workspace</span>
        <h1>Convert a record</h1>
        <p>Upload a land record page, let the AI extract it, then verify and
        correct the result before you download it.</p></div>
      <div class="stepper" aria-label="Progress">{''.join(parts)}</div>
    </div></div>""")


def request_extraction(name: str, payload: bytes) -> dict:
    """Send the document to the backend and return the ``data`` object."""
    base = API_URL.rstrip("/")
    response = requests.post(
        f"{base}/predict",
        files={"file": (name, payload)},
        # Lightning's router rejects uploads that lack these headers.
        headers={"Origin": base, "Referer": f"{base}/"},
        timeout=REQUEST_TIMEOUT,
    )
    response.raise_for_status()
    return response.json()["data"]


def describe_error(error: Exception) -> tuple[str, str]:
    """Turn an exception into a (title, helpful hint) pair for the user."""
    if isinstance(error, requests.ConnectionError):
        return ("Could not reach the extraction service.",
                f"Make sure the API is running at <code>{esc(API_URL)}</code>, then try again.")
    if isinstance(error, requests.Timeout):
        return ("The extraction took too long and was stopped.",
                "Try a smaller file or fewer pages, then try again.")
    if isinstance(error, requests.HTTPError) and error.response is not None:
        detail = ""
        try:
            detail = error.response.json().get("detail", "")
        except (ValueError, AttributeError):
            pass
        return (f"The extraction service returned an error ({error.response.status_code}).",
                esc(detail) if detail else "Check that the file is a readable land record, then try again.")
    if isinstance(error, requests.RequestException):
        return ("Could not process the file.", esc(error))
    return ("The extraction service sent an unexpected response.",
            f"Details: {esc(type(error).__name__)}: {esc(error)}")


def run_extraction(file):
    """Call the API while showing a live processing state. Stores data or an error."""
    st.session_state.pop("error", None)
    card = st.empty()
    clock = st.empty()
    card.html(f"""<div class="idl"><div class="processing" role="status" aria-live="polite">
      <div class="orb">{icon("sparkle")}</div>
      <div><h3>AI is analysing your document</h3>
        <p>Reading the handwriting and rebuilding the table. This can take a few
        minutes for large or multi-page files. Please keep this page open.</p>
        <div class="track"><i></i></div>
        <div class="stages">
          <div class="stage done"><b>{icon("check")}</b>Document sent to the extraction service</div>
          <div class="stage on"><b></b>Reading text and table structure</div>
          <div class="stage"><b></b>Preparing records for review</div>
        </div></div></div></div>""")

    started = time.monotonic()
    pool = ThreadPoolExecutor(max_workers=1)
    try:
        future = pool.submit(request_extraction, file.name, file.getvalue())
        while not future.done():
            seconds = int(time.monotonic() - started)
            clock.html(f'<div class="idl elapsed">Elapsed {seconds // 60:02d}:{seconds % 60:02d}</div>')
            time.sleep(0.5)
        st.session_state["data"] = future.result()
        st.session_state["elapsed"] = time.monotonic() - started
    except requests.RequestException as error:
        st.session_state["error"] = describe_error(error)
    except (ValueError, KeyError, TypeError) as error:  # malformed response body
        st.session_state["error"] = describe_error(error)
    finally:
        pool.shutdown(wait=False)
        card.empty()
        clock.empty()


def upload_panel():
    """Upload card and guidance. Returns the uploaded file (or None)."""
    nonce = st.session_state.setdefault("uploader_nonce", 0)
    left, right = st.columns([1.55, 1], gap="medium")

    with left, st.container(key="upload_card"):
        selected = st.session_state.get(f"uploader_{nonce}") is not None
        title = "Selected document" if selected else "Upload document"
        hint = ("Check the file below, then start the extraction." if selected
                else "Drag and drop a file here, or browse from your device.")
        st.html(f"""<div class="idl"><div class="card-title">{icon("file" if selected else "upload")}{title}</div>
          <div class="card-sub">{hint}</div></div>""")
        file = st.file_uploader(
            "Upload a photo, scan or PDF",
            type=ACCEPTED_TYPES,
            key=f"uploader_{nonce}",
            label_visibility="collapsed",
        )
        if file is None:
            st.html("""<div class="idl"><div class="formats">
              <span>PDF</span><span>JPG</span><span>JPEG</span><span>PNG</span>
              <em>One document at a time</em></div></div>""")

        if file is not None:
            extension = file.name.rsplit(".", 1)[-1].upper() if "." in file.name else "FILE"
            st.html(f"""<div class="idl"><span class="has-file-marker"></span>
              <div class="filecard">
                <div class="badge">{esc(extension[:4])}</div>
                <div class="meta"><div class="name" title="{esc(file.name)}">{esc(file.name)}</div>
                  <div class="info"><span>Format <b>{esc(extension)}</b></span>
                    <span>Size <b>{format_size(file.size)}</b></span>
                    <span>Remove it to choose a different document</span></div></div>
              </div></div>""")
            extract_col, remove_col = st.columns([2.2, 1])
            has_data = st.session_state.get("data") is not None
            extract_col.button(
                "Extract again" if has_data else "Extract records",
                type="secondary" if has_data else "primary",
                icon=":material/auto_awesome:", width="stretch", key="extract",
            )
            if remove_col.button("Remove file", icon=":material/delete:", width="stretch", key="remove"):
                st.session_state["uploader_nonce"] = nonce + 1
                for name in ("data", "file_id", "error", "elapsed"):
                    st.session_state.pop(name, None)
                st.rerun()

    with right, st.container(key="guide_card"):
        st.html(f"""<div class="idl"><div class="card-title">{icon("shield")}For the best result</div>
          <ul class="tips">
            <li>{icon("check")}<span>Use a flat, well-lit page with all four edges visible.</span></li>
            <li>{icon("check")}<span>Avoid shadows, folds and glare across the table.</span></li>
            <li>{icon("check")}<span>Keep the page upright so the rows run left to right.</span></li>
            <li>{icon("check")}<span>Upload one register document per conversion.</span></li>
          </ul></div>""")
    return file


def text_frame(frame: pd.DataFrame) -> pd.DataFrame:
    """All cells as plain strings (empty for missing), for safe comparison."""
    def to_text(value):
        if value is None:
            return ""
        try:
            if pd.isna(value):
                return ""
        except (TypeError, ValueError):
            pass
        return str(value)
    return frame.apply(lambda column: column.map(to_text))


def result_summary(data: dict):
    """Headline, statistics, notices and the two location cards."""
    records = data.get("land_records") or []
    warnings = data.get("warnings") or []
    frame = pd.DataFrame(records)

    pages = len(data.get("document_html") or [])
    if not pages and "page" in frame.columns:
        pages = frame["page"].nunique()
    blank = int(text_frame(frame).eq("").sum().sum()) if not frame.empty else 0
    elapsed = st.session_state.get("elapsed")
    took = f"Processed in {elapsed:.0f}s" if elapsed else "Extraction finished"

    st.html(f"""<div class="idl">
      <div class="result-head"><h2>Extraction results</h2>
        <span class="chip">{icon("check-circle")}{took}</span></div>
      <div class="stats">
        <div class="stat"><span>{icon("table")}Records extracted</span><b>{len(records)}</b><small>Rows in the table</small></div>
        <div class="stat"><span>{icon("file")}Pages read</span><b>{pages or "–"}</b><small>In this document</small></div>
        <div class="stat {'flag' if blank else ''}"><span>{icon("empty")}Empty cells</span><b>{blank}</b><small>Not read, or blank on the page</small></div>
        <div class="stat {'flag' if warnings else ''}"><span>{icon("alert")}Warnings</span><b>{len(warnings)}</b><small>Raised during extraction</small></div>
      </div></div>""")

    st.html(notice("info", "<b>Verify before use.</b> Check every name and number against "
                           "the original before using it."))
    if warnings:
        items = "".join(f"<li>{esc(warning)}</li>" for warning in warnings)
        plural = "warning" if len(warnings) == 1 else "warnings"
        st.html(notice("warn", f"<b>{len(warnings)} extraction {plural}</b>"
                               f'<div class="scroll"><ul>{items}</ul></div>'))

    cards = []
    for title, glyph, key, tag in (
        ("Current location", "pin", "current_location", "Current"),
        ("Location as per record", "book", "record_location", "On record"),
    ):
        fields = data.get(key) or {}
        rows = "".join(
            f'<div class="row"><dt>{esc(str(name).replace("_", " ").title())}</dt>'
            + (f"<dd>{esc(value)}</dd>" if value else '<dd class="none">Not found</dd>')
            + "</div>"
            for name, value in fields.items()
        )
        body = f"<dl>{rows}</dl>" if rows else '<div class="empty">No location details were found.</div>'
        cards.append(f'<div class="loc"><header><div>{icon(glyph)}{title}</div>'
                     f'<span class="chip neutral">{tag}</span></header>{body}</div>')
    st.html(f'<div class="idl"><div class="locs">{"".join(cards)}</div></div>')


def records_tab(data: dict, file):
    """Editable table, correction tracking and CSV downloads."""
    if not data.get("land_records"):
        st.html(empty_state("empty", "No records found",
                            "No records were found in this document. Try a clearer scan or photo."))
        return

    original = pd.DataFrame(data["land_records"]).rename(columns=HEADINGS)
    version = st.session_state.setdefault("editor_version", 0)
    is_image = file.type.startswith("image/")

    head, side = st.columns([3, 1.3], vertical_alignment="center")
    head.html("""<div class="idl"><div class="toolbar"><h3>Extracted records</h3></div>
      <div class="card-sub">Double-click any cell to correct it. Your corrections are
      included in the CSV download.</div></div>""")
    compare = side.toggle("Show original alongside", key="compare", disabled=not is_image,
                          help=None if is_image else "Available for image uploads.")

    if compare and is_image:
        editor_area, preview_area = st.columns([1.5, 1], gap="medium")
        preview_area.image(file.getvalue(), caption="Original document")
    else:
        editor_area = st.container()

    with editor_area:
        table = st.data_editor(
            original,
            hide_index=True,
            width="stretch",
            row_height=40,
            column_config={name: st.column_config.Column(width=width)
                           for name, width in COLUMN_WIDTHS.items() if name in original.columns},
            key=f"editor_{st.session_state.get('file_id')}_{version}",
        )

    # What did the user change compared with the OCR reading?
    changed = text_frame(original).ne(text_frame(table))
    cell_count = int(changed.sum().sum())
    row_count = int(changed.any(axis=1).sum())

    status, reset = st.columns([3, 1], vertical_alignment="center")
    if cell_count:
        cells = "cell" if cell_count == 1 else "cells"
        rows = "row" if row_count == 1 else "rows"
        status.html(f"""<div class="idl"><div class="toolbar">
          <span class="chip gold">{icon("edit")}{cell_count} {cells} corrected in {row_count} {rows}</span></div>
          <div class="legend" style="margin-top:8px"><span><i></i>OCR reading</span>
          <span><i class="c"></i>Corrected by you</span></div></div>""")
        if reset.button("Reset to OCR reading", icon=":material/undo:", width="stretch", key="reset"):
            st.session_state["editor_version"] = version + 1
            st.rerun()
        with st.expander(f"Review corrections ({cell_count})", icon=":material/rule:"):
            highlight = "background-color: #FCEFC9; color: #5C3D08; font-weight: 600"
            styles = changed.apply(lambda column: column.map({True: highlight, False: ""}))
            try:
                st.dataframe(table.style.apply(lambda _: styles, axis=None),
                             hide_index=True, width="stretch", row_height=40)
            except (ValueError, KeyError):  # e.g. duplicate column names
                st.dataframe(table, hide_index=True, width="stretch")
            log = [{"Row": row + 1, "Field": changed.columns[col],
                    "OCR reading": original.iat[row, col],
                    "Corrected value": table.iat[row, col]}
                   for row, col in zip(*changed.to_numpy().nonzero())]
            st.dataframe(pd.DataFrame(log).astype(str), hide_index=True, width="stretch")
    else:
        status.html(f"""<div class="idl"><div class="toolbar">
          <span class="chip neutral">{icon("scan")}OCR reading · no corrections yet</span></div></div>""")

    primary, secondary, _ = st.columns([1.3, 1.3, 1.4])
    primary.download_button(
        "Download corrected CSV" if cell_count else "Download CSV",
        table.to_csv(index=False).encode("utf-8-sig"),
        file_name="land_records.csv",
        mime="text/csv",
        type="primary", icon=":material/download:", width="stretch", key="download_csv",
    )
    if cell_count:
        secondary.download_button(
            "Download OCR reading (CSV)",
            original.to_csv(index=False).encode("utf-8-sig"),
            file_name="land_records_ocr_original.csv",
            mime="text/csv",
            icon=":material/download:", width="stretch", key="download_ocr_csv",
        )


def digital_copy_tab(data: dict):
    """Read-only page-like copy of the OCR reading, with HTML download."""
    pages = "".join(f'<div class="copy">{page}</div>' for page in data.get("document_html", []))
    if not pages:
        st.html(empty_state("layers", "Digital copy not available",
                            "Not available. Update table_extractor.py and restart the API."))
        return

    st.html(notice("info", "<b>This is the OCR reading.</b> It shows what the AI read from the "
                           "page. Edits you make in the records table are not applied here."))
    st.html(COPY_STYLE + pages)
    st.caption("This shows the OCR reading. Table edits are not applied here.")
    st.download_button(
        "Download digital copy",
        f'<meta charset="utf-8">{COPY_STYLE}{pages}',
        file_name="digital_copy.html",
        mime="text/html",
        icon=":material/download:", key="download_copy",
    )


def original_tab(file):
    """Preview of the uploaded document."""
    if file.type.startswith("image/"):
        st.image(file.getvalue(), caption=file.name)
    else:
        st.html(empty_state("file", "Preview is available for images only",
                            f"{esc(file.name)} is a PDF. Open the file on your device to "
                            "compare it with the extracted records."))


def convert():
    st.html(STYLE)
    uploader_key = f"uploader_{st.session_state.get('uploader_nonce', 0)}"
    file_present = st.session_state.get(uploader_key) is not None
    step = 3 if st.session_state.get("data") is not None and file_present else 2 if file_present else 1
    page_header(step)

    file = upload_panel()
    if file is None:
        st.session_state.pop("data", None)
        st.session_state.pop("error", None)
        st.html(empty_state("table", "Your extracted records will appear here",
                            "Upload a document to begin. After extraction you can review, "
                            "correct and download the records."))
        footer()
        return

    # A different file invalidates the previous result.
    if st.session_state.get("file_id") != file.file_id:
        for name in ("data", "error", "elapsed"):
            st.session_state.pop(name, None)
        st.session_state["file_id"] = file.file_id
        st.session_state["editor_version"] = 0

    if st.session_state.get("extract"):
        run_extraction(file)
        st.rerun()  # redraw the header and buttons for the new state

    if "error" in st.session_state:
        title, hint = st.session_state["error"]
        st.html(notice("error", f'<b>{title}</b><span class="hint">{hint}</span>'))

    data = st.session_state.get("data")
    if data is None:
        if "error" not in st.session_state:
            st.html(empty_state("sparkle", "Ready to extract",
                                "Select <b>Extract records</b> to let the AI read this document."))
        footer()
        return

    result_summary(data)

    st.html('<div style="height:10px"></div>')
    records, copy, original = st.tabs(
        [":material/edit_note: Edit Records", ":material/article: Digital Copy",
         ":material/image: Original Document"])
    with records:
        records_tab(data, file)
    with copy:
        digital_copy_tab(data)
    with original:
        original_tab(file)

    footer()


# ─────────────────────────────────────────────────────────────────────────────
# 7. Navigation
# ─────────────────────────────────────────────────────────────────────────────
home_page = st.Page(home, title="Home", default=True)
convert_page = st.Page(convert, title="Convert", url_path="convert")
st.navigation([home_page, convert_page], position="top").run()
