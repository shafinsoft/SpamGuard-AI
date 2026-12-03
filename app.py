import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import joblib
import re
import html
from datetime import datetime
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="SpamGuard AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

for _k, _v in {
    "theme.base": "light",
    "theme.primaryColor": "#2F6B5E",
    "theme.backgroundColor": "#F6F1E9",
    "theme.secondaryBackgroundColor": "#FFFDF9",
    "theme.textColor": "#2B2A28",
}.items():
    try:
        st._config.set_option(_k, _v)
    except Exception:
        pass

# --------------------------------------------------
# THEME: warm paper, pine green, terracotta, amber
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&display=swap');

@property --p { syntax: '<number>';  inherits: false; initial-value: 0; }
@property --n { syntax: '<integer>'; inherits: false; initial-value: 0; }
@property --i { syntax: '<integer>'; inherits: false; initial-value: 0; }
@property --d { syntax: '<integer>'; inherits: false; initial-value: 0; }

:root {
    --bg: #F6F1E9;  --surface: #FFFDF9;  --soft: #FBF7F0;  --line: #E8DFD0;  --line-2: #D9CDB8;
    --ink: #2B2A28; --ink-2: #5C564C;    --muted: #8A8377;
    --pine: #2F6B5E; --pine-d: #255347;  --terra: #C8643B;  --amber: #D9A441;
    --spam: #B5483A; --spam-bg: #F7E3DE; --spam-ink: #9C3A2D;
    --ham: #4F8A5B;  --ham-bg: #E3EFE1;  --ham-ink: #3F7149;
    --side: #1F2B28;
}

/* ---------- Keyframes ---------- */
@keyframes rise     { from { opacity: 0; transform: translateY(16px); } to { opacity: 1; transform: none; } }
@keyframes slideIn  { from { opacity: 0; transform: translateX(-20px); } to { opacity: 1; transform: none; } }
@keyframes fade     { from { opacity: 0; } to { opacity: 1; } }
@keyframes countUp  { from { --n: 0; --i: 0; --d: 0; } }
@keyframes fillring { from { --p: 0; } }
@keyframes grow     { from { width: 0; } }
@keyframes spin     { to { transform: rotate(360deg); } }
@keyframes bgmove   { to { background-position: 85% 12%, 12% 88%, 0 0; } }
@keyframes float    { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-4px); } }
@keyframes softPulse{ 0%,100% { box-shadow: 0 0 0 0 rgba(200,100,59,.45); } 50% { box-shadow: 0 0 0 7px rgba(200,100,59,0); } }
@keyframes spamPulse{ 0%,100% { box-shadow: 0 0 0 0 rgba(181,72,58,.40); } 50% { box-shadow: 0 0 0 9px rgba(181,72,58,0); } }
@keyframes hamPulse { 0%,100% { box-shadow: 0 0 0 0 rgba(79,138,91,.40); } 50% { box-shadow: 0 0 0 9px rgba(79,138,91,0); } }
@keyframes breathe  { 0%,100% { box-shadow: 0 6px 16px rgba(47,107,94,.22); } 50% { box-shadow: 0 8px 24px rgba(47,107,94,.38); } }
@keyframes lineRun  { 0% { background-position: 0 0; } 100% { background-position: 200% 0; } }
@keyframes lineGrow { to { width: 26px; } }

html, body, .stApp, [class*="css"] { font-family: 'DM Sans', sans-serif; }

/* ---------- Warm paper background ---------- */
.stApp {
    background:
        radial-gradient(circle, rgba(217,164,65,.16), transparent 62%) no-repeat,
        radial-gradient(circle, rgba(47,107,94,.13), transparent 62%) no-repeat,
        #F6F1E9;
    background-size: 820px 820px, 820px 820px, auto;
    background-position: 100% -10%, 0% 110%, 0 0;
    animation: bgmove 26s ease-in-out infinite alternate;
    color: var(--ink);
}
.stApp p, .stApp label, .stApp li, .stApp span { color: inherit; }
[data-testid="stHeader"] { background: transparent; }
[data-testid="stHeader"] * { color: var(--ink-2) !important; }
[data-testid="stAppDeployButton"], .stDeployButton { display: none !important; }
[data-testid="stExpandSidebarButton"], [data-testid="collapsedControl"] {
    display: flex !important; visibility: visible !important; opacity: 1 !important;
}
.block-container { max-width: 1180px; padding-top: 2rem; padding-bottom: 2rem; }

[data-testid="stMain"] [data-testid="stElementContainer"] { animation: rise .65s cubic-bezier(.2,.8,.2,1) both; }
[data-testid="stMain"] [data-testid="stElementContainer"]:nth-child(2) { animation-delay: .07s; }
[data-testid="stMain"] [data-testid="stElementContainer"]:nth-child(3) { animation-delay: .14s; }
[data-testid="stMain"] [data-testid="stElementContainer"]:nth-child(4) { animation-delay: .21s; }
[data-testid="stMain"] [data-testid="stElementContainer"]:nth-child(5) { animation-delay: .28s; }
[data-testid="stMain"] [data-testid="stElementContainer"]:nth-child(n+6) { animation-delay: .35s; }

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] { background: linear-gradient(180deg, #223130 0%, #19231F 100%); border-right: none; }
[data-testid="stSidebar"] * { color: #E9E3D6 !important; }
[data-testid="stSidebar"] hr { border-color: rgba(255,255,255,.08); margin: 16px 0; }
[data-testid="stSidebar"] [role="radiogroup"] { gap: 6px; }
[data-testid="stSidebar"] [data-baseweb="radio"] > div:first-child { display: none !important; }
[data-testid="stSidebar"] [data-baseweb="radio"] { width: 100% !important; margin: 0 !important; }
[data-testid="stSidebar"] [data-testid="stRadio"] > div { width: 100%; }

[data-testid="stSidebar"] [role="radiogroup"] label {
    position: relative; overflow: hidden; width: 100%; cursor: pointer;
    padding: 12px 16px; border-radius: 12px; border-left: 3px solid transparent;
    transition: transform .25s cubic-bezier(.2,.8,.2,1), background .25s, border-color .25s, padding .25s;
    animation: slideIn .6s cubic-bezier(.2,.8,.2,1) both;
}
[data-testid="stSidebar"] [role="radiogroup"] label:nth-child(1) { animation-delay: .10s; }
[data-testid="stSidebar"] [role="radiogroup"] label:nth-child(2) { animation-delay: .18s; }
[data-testid="stSidebar"] [role="radiogroup"] label:nth-child(3) { animation-delay: .26s; }
[data-testid="stSidebar"] [role="radiogroup"] label:nth-child(4) { animation-delay: .34s; }
[data-testid="stSidebar"] [role="radiogroup"] label:nth-child(5) { animation-delay: .42s; }
[data-testid="stSidebar"] [role="radiogroup"] label::after {
    content: ""; position: absolute; top: 0; left: -80%; width: 50%; height: 100%;
    background: linear-gradient(110deg, transparent, rgba(255,255,255,.08), transparent);
    transform: skewX(-20deg); transition: left .7s;
}
[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: rgba(255,255,255,.06); border-left-color: rgba(224,164,88,.65);
    transform: translateX(8px); padding-left: 20px;
}
[data-testid="stSidebar"] [role="radiogroup"] label:hover::after { left: 140%; }
[data-testid="stSidebar"] [role="radiogroup"] label:active { transform: translateX(8px) scale(.97); }
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(90deg, rgba(224,164,88,.22), rgba(224,164,88,.04));
    border-left-color: #E0A458; transform: translateX(6px);
}
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) p { color: #FFFFFF !important; font-weight: 700; }

.brand { display:flex; align-items:center; gap:12px; padding: 6px 4px 0; animation: fade .8s both; }
.brand .logo {
    width: 46px; height: 46px; border-radius: 14px; display:flex; align-items:center; justify-content:center;
    background: linear-gradient(135deg, #E0A458, #C8643B); font-size: 23px;
    box-shadow: 0 8px 20px rgba(200,100,59,.35); animation: float 3.4s ease-in-out infinite;
}
.brand .name { font-family: 'Fraunces', serif; font-size: 21px; font-weight: 600; letter-spacing: -.3px; color:#FFFFFF !important; }
.brand .name span { color: #E0A458 !important; font-style: italic; }
.brand-line {
    height: 2px; margin: 18px 0 6px; border-radius: 2px;
    background: linear-gradient(90deg, transparent, #E0A458, #7FB59E, #E0A458, transparent); background-size: 200% 100%;
    animation: lineRun 4s linear infinite;
}
.menu-label { font-size: 10.5px; font-weight: 700; letter-spacing: 2px; color:#8E9A92 !important; margin: 16px 0 8px 6px; }
.side-status {
    margin-top: 46vh; display:flex; align-items:center; gap:10px; padding: 12px 14px; border-radius: 12px;
    background: rgba(255,255,255,.05); border: 1px solid rgba(255,255,255,.09); font-size: 12.5px; font-weight: 600;
    animation: fade 1.4s both;
}
.side-status i { width: 9px; height: 9px; border-radius: 50%; background:#8FCB9B; animation: hamPulse 2.2s infinite; }
.side-status span { color:#CFE5D3 !important; }

/* ---------- Page header ---------- */
.ph { margin: 2px 0 28px; }
.ph .eyebrow { display:inline-flex; align-items:center; gap:10px; font-size: 11.5px; font-weight: 700; letter-spacing: 2.2px; text-transform: uppercase; color: var(--terra); }
.ph .eyebrow::before { content:""; height: 2px; width: 0; background: var(--terra); border-radius: 2px; animation: lineGrow .9s .2s forwards; }
.ph h1 { font-family: 'Fraunces', serif; font-size: 38px !important; font-weight: 600 !important; color: var(--ink) !important; margin: 8px 0 4px !important; letter-spacing: -.8px; padding: 0 !important; }
.ph p { color: var(--muted) !important; font-size: 15px; margin: 0; }

/* ---------- Cards ---------- */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: var(--surface); border: 1px solid var(--line) !important; border-radius: 20px; padding: 10px 12px;
    box-shadow: 0 6px 22px rgba(90,70,40,.07);
    transition: box-shadow .35s, border-color .35s;
}
[data-testid="stVerticalBlockBorderWrapper"]:hover { border-color: var(--line-2) !important; box-shadow: 0 12px 34px rgba(90,70,40,.12); }
.sec { display:flex; align-items:center; gap:10px; font-size: 15.5px; font-weight: 700; color: var(--ink); margin: 2px 0 16px; }
.sec::before { content:""; width: 8px; height: 8px; border-radius: 50%; background: var(--terra); animation: softPulse 2.4s infinite; }
.sec .sec-r { margin-left: auto; font-size: 12.5px; font-weight: 600; color: var(--muted); font-variant-numeric: tabular-nums; }

/* ---------- KPI + animated numbers ---------- */
.kpi {
    min-height: 118px; background: var(--surface); border: 1px solid var(--line); border-radius: 18px;
    padding: 18px 20px 20px; position: relative; overflow: hidden; box-shadow: 0 6px 20px rgba(90,70,40,.06);
    transition: transform .3s cubic-bezier(.2,.8,.2,1), border-color .3s, box-shadow .3s;
}
.kpi:hover { transform: translateY(-5px); border-color: color-mix(in srgb, var(--c) 45%, var(--line)); box-shadow: 0 16px 34px rgba(90,70,40,.13); }
.kpi .k-top { display:flex; justify-content:space-between; align-items:center; margin-bottom: 12px; }
.kpi .k-lbl { font-size: 11.5px; font-weight: 700; color: var(--muted); text-transform: uppercase; letter-spacing: 1px; }
.kpi .k-ico { width: 34px; height: 34px; border-radius: 11px; display:flex; align-items:center; justify-content:center; font-size: 16px; background: color-mix(in srgb, var(--c) 15%, #FFFDF9); transition: transform .35s; }
.kpi:hover .k-ico { transform: rotate(-10deg) scale(1.15); }
.kpi .k-val { font-family: 'Fraunces', serif; font-size: 34px; font-weight: 600; color: var(--ink); line-height: 1.1; letter-spacing: -.5px; }
.kpi .k-bar { position:absolute; left: 20px; bottom: 0; height: 3px; width: 44px; border-radius: 3px 3px 0 0; background: var(--c); transition: width .35s; animation: grow 1s ease-out; }
.kpi:hover .k-bar { width: calc(100% - 40px); }

.num { counter-reset: num var(--n); animation: countUp 1.3s cubic-bezier(.2,.8,.2,1) both; }
.num::after { content: counter(num); }
.pct  { counter-reset: ci var(--i) cd var(--d); animation: countUp 1.5s cubic-bezier(.2,.8,.2,1) both; }
.pct::after  { content: counter(ci) "." counter(cd, decimal-leading-zero) "%"; }
.pct1 { counter-reset: ci var(--i) cd var(--d); animation: countUp 1.5s cubic-bezier(.2,.8,.2,1) both; }
.pct1::after { content: counter(ci) "." counter(cd) "%"; }

/* ---------- Inputs ---------- */
[data-testid="stWidgetLabel"] p { color: var(--ink-2) !important; font-size: 13px !important; font-weight: 600 !important; }
[data-testid="stTextArea"] textarea, [data-testid="stTextInput"] input, [data-baseweb="select"] > div {
    background: #FFFFFF !important; border: 1px solid #DDD3C1 !important; border-radius: 12px !important; color: var(--ink) !important;
    transition: border-color .25s, box-shadow .25s;
}
[data-testid="stTextArea"] textarea:hover, [data-testid="stTextInput"] input:hover { border-color: #C9BCA3 !important; }
[data-testid="stTextArea"] textarea:focus, [data-testid="stTextInput"] input:focus,
[data-baseweb="select"] > div:focus-within, [data-baseweb="select"] > div:hover {
    border-color: var(--pine) !important; box-shadow: 0 0 0 4px rgba(47,107,94,.13) !important;
}
[data-testid="stTextArea"] > div, [data-testid="stTextInput"] > div > div { border: none !important; background: transparent !important; box-shadow: none !important; }
::placeholder { color: #A59D8D !important; opacity: 1; }
[data-baseweb="select"] span, [data-baseweb="select"] div { color: var(--ink) !important; }
[data-baseweb="select"] svg { fill: var(--muted) !important; }
[data-baseweb="popover"] > div, [data-baseweb="popover"] [role="listbox"], [data-baseweb="menu"] { background: #FFFFFF !important; border: 1px solid var(--line); border-radius: 12px; animation: fade .2s both; }
[data-baseweb="menu"] li { color: var(--ink) !important; transition: background .15s, padding .15s; }
[data-baseweb="menu"] li:hover, [data-baseweb="menu"] li[aria-selected="true"] { background: #F3ECDD !important; padding-left: 20px; }

/* ---------- Buttons ---------- */
.stButton > button, .stDownloadButton > button {
    position: relative; overflow: hidden;
    background-image: linear-gradient(135deg, #3A7C6D, #2F6B5E) !important;
    border: none !important; border-radius: 12px !important; font-weight: 700 !important; min-height: 48px;
    transition: transform .2s, filter .2s; animation: breathe 3.4s ease-in-out infinite;
}
.stButton > button::after, .stDownloadButton > button::after {
    content: ""; position: absolute; top: 0; left: -120%; width: 55%; height: 100%;
    background: linear-gradient(120deg, transparent, rgba(255,255,255,.35), transparent); transform: skewX(-20deg); transition: left .7s;
}
.stButton > button:hover::after, .stDownloadButton > button:hover::after { left: 150%; }
.stButton > button p, .stDownloadButton > button p { color: #FFFFFF !important; font-weight: 700; }
.stButton > button:hover, .stDownloadButton > button:hover { transform: translateY(-3px); filter: brightness(1.07); }
.stButton > button:active, .stDownloadButton > button:active { transform: translateY(0) scale(.97); }

/* Secondary buttons (Clear) */
.stButton > button[kind="secondary"], .stButton > button[data-testid="stBaseButton-secondary"] {
    background-image: none !important; background: #FFFFFF !important;
    border: 1px solid var(--line-2) !important; box-shadow: none !important; animation: none !important;
}
.stButton > button[kind="secondary"] p, .stButton > button[data-testid="stBaseButton-secondary"] p { color: var(--ink-2) !important; }
.stButton > button[kind="secondary"]:hover, .stButton > button[data-testid="stBaseButton-secondary"]:hover {
    background: #F3ECDD !important; border-color: var(--terra) !important; filter: none;
}
.stButton > button[kind="secondary"]:hover p, .stButton > button[data-testid="stBaseButton-secondary"]:hover p { color: var(--terra) !important; }

/* ---------- Alerts / spinner ---------- */
[data-testid="stAlert"] { background: #FFF6E3 !important; border: 1px solid #EFD9A8; border-radius: 12px; animation: slideIn .4s both; }
[data-testid="stAlert"] * { color: #5A4515 !important; }
[data-testid="stSpinner"] * { color: var(--ink-2) !important; }

/* ---------- Ring + result ---------- */
.ring {
    --c: #2F6B5E; position: relative; width: 176px; height: 176px; border-radius: 50%; display:grid; place-items:center; margin: 4px auto 0;
    background: conic-gradient(var(--c) calc(var(--p) * 1%), #EAE2D3 0);
    box-shadow: 0 10px 30px color-mix(in srgb, var(--c) 22%, transparent);
    animation: fillring 1.5s cubic-bezier(.2,.8,.2,1) both;
}
.ring .ring-in { position: relative; z-index: 1; width: 80%; height: 80%; border-radius: 50%; background: var(--surface); display:flex; flex-direction:column; align-items:center; justify-content:center; }
.ring .ring-val { font-family:'Fraunces', serif; font-size: 32px; font-weight: 600; color: var(--ink); line-height: 1; }
.ring .ring-lbl { font-size: 10.5px; font-weight: 700; letter-spacing: 1.8px; text-transform: uppercase; color: var(--muted); margin-top: 6px; }
.ring.idle { background: #EAE2D3; box-shadow: none; animation: none; }
.ring.idle::before { content:""; position:absolute; inset:0; border-radius:50%; background: conic-gradient(from 0deg, transparent 0 62%, rgba(47,107,94,.85)); animation: spin 1.8s linear infinite; }
.ring.idle .ring-val { color: #B9B09E; }

.res { text-align:center; padding: 6px 4px 4px; }
.res .badge { display:inline-block; padding: 6px 16px; border-radius: 999px; font-size: 12px; font-weight: 800; letter-spacing: 1.6px; margin-top: 20px; }
.res.spam .badge { background: var(--spam-bg); color: var(--spam-ink); border: 1px solid #E9B9AF; animation: spamPulse 2s infinite; }
.res.ham  .badge { background: var(--ham-bg);  color: var(--ham-ink);  border: 1px solid #B5D3B3; animation: hamPulse 2.6s infinite; }
.res .title { font-family:'Fraunces', serif; font-size: 28px; font-weight: 600; color: var(--ink); letter-spacing: -.5px; margin: 12px 0 4px; animation: rise .7s .15s both; }
.res .sub { font-size: 14px; color: var(--muted); margin-bottom: 22px; animation: rise .7s .25s both; }
.meter { text-align:left; }
.meter .row { display:flex; justify-content:space-between; font-size: 13px; color: var(--ink-2); margin-bottom: 6px; font-weight: 600; }
.meter .row b { font-variant-numeric: tabular-nums; color: var(--ink); font-weight: 700; }
.meter .bar { height: 8px; background: #EAE2D3; border-radius: 999px; overflow:hidden; margin-bottom: 15px; }
.meter .bar i { display:block; height:100%; border-radius: 999px; animation: grow 1.3s cubic-bezier(.2,.8,.2,1) both; }
.idle-box { text-align:center; padding: 26px 10px 18px; }
.idle-box .t { font-family:'Fraunces', serif; font-size: 20px; font-weight: 600; color: var(--ink-2); margin-top: 18px; }
.idle-box .s { font-size: 13.5px; color: var(--muted); margin-top: 4px; }

/* ---------- Activity feed ---------- */
.feed-item { display:flex; align-items:center; gap:14px; padding: 13px 8px; border-bottom: 1px solid #F0E8DA; border-radius: 10px;
             transition: background .25s, transform .25s; animation: slideIn .6s cubic-bezier(.2,.8,.2,1) both; }
.feed-item:nth-child(1) { animation-delay: .05s; } .feed-item:nth-child(2) { animation-delay: .12s; }
.feed-item:nth-child(3) { animation-delay: .19s; } .feed-item:nth-child(4) { animation-delay: .26s; }
.feed-item:nth-child(5) { animation-delay: .33s; }
.feed-item:hover { background: var(--soft); transform: translateX(6px); }
.feed-item:last-child { border-bottom: none; }
.feed-item .dot { width: 10px; height: 10px; border-radius: 50%; flex: none; }
.feed-item .dot.spam { background: var(--spam); animation: spamPulse 2.2s infinite; }
.feed-item .dot.ham  { background: var(--ham);  animation: hamPulse 2.8s infinite; }
.feed-item .fi-body { flex: 1; min-width: 0; }
.feed-item .fi-msg { font-size: 13.5px; color: var(--ink); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.feed-item .fi-meta { font-size: 11.5px; color: var(--muted); margin-top: 3px; font-variant-numeric: tabular-nums; }
.feed-item .fi-conf { font-family:'Fraunces', serif; font-size: 15px; font-weight: 600; color: var(--ink); }

/* ---------- Table ---------- */
.tbl-wrap { max-height: 460px; overflow: auto; border-radius: 12px; }
.tbl { width: 100%; border-collapse: collapse; font-size: 13.5px; }
.tbl th { position: sticky; top: 0; z-index: 2; background: var(--surface); text-align:left; color: var(--muted); font-size: 11px; font-weight: 700;
          text-transform: uppercase; letter-spacing: 1px; padding: 10px 14px; border-bottom: 1px solid var(--line); white-space: nowrap; }
.tbl td { padding: 13px 14px; border-bottom: 1px solid #F0E8DA; color: var(--ink); vertical-align: middle; transition: background .2s; }
.tbl tbody tr { animation: slideIn .55s cubic-bezier(.2,.8,.2,1) both; }
.tbl tbody tr:nth-child(1) { animation-delay: .03s; } .tbl tbody tr:nth-child(2) { animation-delay: .07s; }
.tbl tbody tr:nth-child(3) { animation-delay: .11s; } .tbl tbody tr:nth-child(4) { animation-delay: .15s; }
.tbl tbody tr:nth-child(5) { animation-delay: .19s; } .tbl tbody tr:nth-child(n+6) { animation-delay: .23s; }
.tbl tbody tr:hover td { background: var(--soft); }
.tbl .mono { font-size: 12.5px; color: var(--muted); white-space: nowrap; font-variant-numeric: tabular-nums; }
.tbl .clip { max-width: 380px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; color: var(--ink-2); }
.pill { display:inline-block; padding: 3px 12px; border-radius: 999px; font-size: 12px; font-weight: 700; transition: transform .2s; }
.pill:hover { transform: scale(1.08); }
.pill.spam { background: var(--spam-bg); color: var(--spam-ink); }
.pill.ham  { background: var(--ham-bg);  color: var(--ham-ink); }
.pill.ds   { background: rgba(217,164,65,.20); color: #8A6516; }
.cbar { display:flex; align-items:center; gap:10px; min-width: 130px; }
.cbar .t { flex:1; height: 6px; background: #EAE2D3; border-radius: 999px; overflow:hidden; }
.cbar .t i { display:block; height:100%; background: linear-gradient(90deg, #2F6B5E, #7FB59E); border-radius: 999px; animation: grow 1.1s ease-out both; }
.cbar span { font-size: 12px; color: var(--ink); font-weight: 600; font-variant-numeric: tabular-nums; }

/* ---------- Misc ---------- */
.empty { text-align:center; padding: 40px 10px; color: var(--muted); }
.empty .e-ico { font-size: 38px; margin-bottom: 8px; display:inline-block; animation: float 3s ease-in-out infinite; }
.empty .e-txt { font-size: 14px; font-weight: 500; }
.spec { font-size: 14px; color: var(--muted); line-height: 2.2; }
.spec b { color: var(--ink); font-weight: 600; display:inline-block; min-width: 140px; }
.spec .tag { display:inline-block; padding: 2px 12px; border-radius: 999px; background: #EDF3EF; color: var(--pine-d); border: 1px solid #CFE0D6; font-weight:600; font-size: 12.5px; transition: transform .2s, background .2s; }
.spec .tag:hover { transform: translateY(-2px); background: #E0ECE5; }
[data-testid="stCaptionContainer"] { color: var(--muted) !important; }
::-webkit-scrollbar { width: 9px; height: 9px; }
::-webkit-scrollbar-thumb { background: #D8CDB8; border-radius: 9px; }
::-webkit-scrollbar-thumb:hover { background: #C4B79E; }
hr { border-color: var(--line) !important; }

/* ---------- Footer ---------- */
.footer { margin-top: 42px; padding: 22px 0 6px; border-top: 1px solid var(--line); text-align:center; font-size: 13px; color: var(--muted); animation: fade 1.6s both; }
.footer b { color: var(--ink); font-weight: 700; letter-spacing:.3px; }
.footer .dot { margin: 0 10px; color: var(--line-2); }

@media (prefers-reduced-motion: reduce) {
    * { animation: none !important; transition: none !important; }
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# LOAD TRAINED MODELS
# --------------------------------------------------

MODEL_PATH = Path(__file__).parent / "spam_models.joblib"

@st.cache_resource
def load_models():
    return joblib.load(MODEL_PATH)

try:
    models = load_models()
except Exception as e:
    st.error(f"Unable to load trained models: {e}")
    st.stop()

# --------------------------------------------------
# PREPROCESSING
# Matches the Colab notebook
# --------------------------------------------------

HTML_TAG_RE = re.compile(r'</?[a-zA-Z!][^>]*>')
URL_RE = re.compile(
    r'https?\s*:\s*/\s*/\s*\S+(?:\s+[./?=&_-]\s*\S+)*|'
    r'www\s*\.\s*\S+(?:\s+[./?=&_-]\s*\S+)*'
)
EMAIL_RE = re.compile(
    r'[\w.+-]+\s*@\s*[\w-]+(?:\s*\.\s*[\w-]+)*'
)
EMOJI_RE = re.compile(
    '[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF]+'
)
NUM_RE = re.compile(r'\d+')
WS_RE = re.compile(r'\s+')

def clean_text(text):
    text = html.unescape(str(text))
    text = HTML_TAG_RE.sub(' ', text)
    text = URL_RE.sub(' ', text)
    text = EMAIL_RE.sub(' ', text)
    text = EMOJI_RE.sub(' ', text)
    text = NUM_RE.sub(' ', text)
    text = text.lower()
    return WS_RE.sub(' ', text).strip()


def preprocess(text, config, stop_words):
    tokens = re.findall(r'[a-z]+', clean_text(text))

    if config["remove_stop"]:
        tokens = [t for t in tokens if t not in stop_words]

    if config["do_stem"]:
        from nltk.stem import PorterStemmer
        stemmer = PorterStemmer()
        tokens = [stemmer.stem(t) for t in tokens]

    return tokens


# --------------------------------------------------
# PREDICTION
# --------------------------------------------------

def predict_spam(text, dataset):
    bundle = models[dataset]

    tokens = preprocess(
        text,
        bundle["preprocessing"],
        bundle["stop_words"]
    )

    processed_text = " ".join(tokens)

    vector = bundle["vectorizer"].transform([processed_text])

    prediction = int(bundle["model"].predict(vector)[0])

    probabilities = bundle["model"].predict_proba(vector)[0]

    classes = list(bundle["model"].classes_)
    spam_index = classes.index(1)
    ham_index = classes.index(0)

    return {
        "prediction": "Spam" if prediction == 1 else "Ham",
        "spam_probability": float(probabilities[spam_index]),
        "ham_probability": float(probabilities[ham_index]),
        "confidence": float(max(probabilities)),
        "processed_text": processed_text
    }


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

if "total_predictions" not in st.session_state:
    st.session_state.total_predictions = 0

if "last_result" not in st.session_state:
    st.session_state.last_result = {}


def run_analysis(text, dataset):
    result = predict_spam(text, dataset)
    st.session_state.last_result[dataset] = result
    st.session_state.history.insert(
        0,
        {
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Dataset": dataset,
            "Prediction": result["prediction"],
            "Confidence": round(result["confidence"] * 100, 2),
            "Message": text[:250]
        }
    )
    st.session_state.total_predictions += 1


# --------------------------------------------------
# UI HELPERS
# --------------------------------------------------

def clear_sms():
    st.session_state["sms_text"] = ""
    st.session_state.last_result.pop("SMS", None)


def clear_email():
    st.session_state["email_subject"] = ""
    st.session_state["email_body"] = ""
    st.session_state.last_result.pop("Enron", None)


def num(v):
    return f'<span class="num" style="--n:{int(v)}"></span>'

def pct(v, decimals=2):
    scale = 10 ** decimals
    r = round(float(v), decimals)
    i = int(r)
    d = int(round((r - i) * scale))
    cls = "pct" if decimals == 2 else "pct1"
    return f'<span class="{cls}" style="--i:{i};--d:{d}"></span>'

def page_header(eyebrow, title, subtitle):
    st.markdown(
        f'<div class="ph"><div class="eyebrow">{eyebrow}</div><h1>{title}</h1><p>{subtitle}</p></div>',
        unsafe_allow_html=True
    )

def sec(title, right=""):
    r = f'<span class="sec-r">{right}</span>' if right else ""
    st.markdown(f'<div class="sec">{title}{r}</div>', unsafe_allow_html=True)

def kpi(icon, label, value_html, color, delay=0.0):
    return (f'<div class="kpi" style="--c:{color};animation:rise .7s {delay}s both">'
            f'<div class="k-top"><span class="k-lbl">{label}</span>'
            f'<span class="k-ico">{icon}</span></div><div class="k-val">{value_html}</div>'
            f'<div class="k-bar"></div></div>')

def empty(icon, text):
    st.markdown(f'<div class="empty"><div class="e-ico">{icon}</div><div class="e-txt">{text}</div></div>',
                unsafe_allow_html=True)

def ring(value, color, label):
    if value is None:
        return ('<div class="ring idle"><div class="ring-in"><div class="ring-val">—</div>'
                f'<div class="ring-lbl">{label}</div></div></div>')
    return (f'<div class="ring" style="--p:{value:.1f};--c:{color}"><div class="ring-in">'
            f'<div class="ring-val">{pct(value, 1)}</div><div class="ring-lbl">{label}</div></div></div>')

def style_fig(fig, height=300):
    fig.update_layout(
        height=height, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#5C564C", family="Inter"),
        margin=dict(t=10, b=10, l=10, r=10),
        transition=dict(duration=600, easing="cubic-in-out")
    )
    return fig

def render_table(df, formatters=None):
    formatters = formatters or {}
    head = "".join(f"<th>{html.escape(str(c))}</th>" for c in df.columns)
    body = ""
    for _, row in df.iterrows():
        cells = ""
        for c in df.columns:
            v = row[c]
            cells += f"<td>{formatters[c](v) if c in formatters else html.escape(str(v))}</td>"
        body += f"<tr>{cells}</tr>"
    st.markdown(
        f'<div class="tbl-wrap"><table class="tbl"><thead><tr>{head}</tr></thead>'
        f'<tbody>{body}</tbody></table></div>',
        unsafe_allow_html=True
    )

HISTORY_FORMATTERS = {
    "Date": lambda v: f'<span class="mono">{html.escape(str(v))}</span>',
    "Dataset": lambda v: f'<span class="pill ds">{html.escape(str(v))}</span>',
    "Prediction": lambda v: f'<span class="pill {"spam" if v == "Spam" else "ham"}">{html.escape(str(v))}</span>',
    "Confidence": lambda v: f'<div class="cbar"><div class="t"><i style="width:{float(v):.0f}%"></i></div><span>{float(v):.2f}%</span></div>',
    "Message": lambda v: f'<div class="clip">{html.escape(str(v))}</div>',
}

def render_result(result):
    with st.container(border=True):
        sec("Result")

        if result is None:
            st.markdown(
                '<div class="idle-box">' + ring(None, "#2F6B5E", "scanning") +
                '<div class="t">Awaiting analysis</div>'
                '<div class="s">Results will appear here</div></div>',
                unsafe_allow_html=True
            )
            return

        is_spam = result["prediction"] == "Spam"
        spam_p = result["spam_probability"] * 100
        ham_p = result["ham_probability"] * 100
        conf = result["confidence"] * 100
        accent = "#B5483A" if is_spam else "#4F8A5B"

        if is_spam:
            head = ('<span class="badge">SPAM</span><div class="title">Spam Detected</div>'
                    '<div class="sub">This message looks unsolicited or suspicious.</div>')
        else:
            head = ('<span class="badge">HAM</span><div class="title">Legitimate Message</div>'
                    '<div class="sub">No spam patterns were detected.</div>')

        st.markdown(
            f'<div class="res {"spam" if is_spam else "ham"}">{ring(spam_p, accent, "spam score")}{head}'
            f'<div class="meter">'
            f'<div class="row"><span>Ham probability</span><b>{pct(ham_p)}</b></div>'
            f'<div class="bar"><i style="width:{ham_p:.1f}%;background:#4F8A5B"></i></div>'
            f'<div class="row"><span>Spam probability</span><b>{pct(spam_p)}</b></div>'
            f'<div class="bar"><i style="width:{spam_p:.1f}%;background:#B5483A;animation-delay:.1s"></i></div>'
            f'<div class="row"><span>Model confidence</span><b>{pct(conf)}</b></div>'
            f'<div class="bar"><i style="width:{conf:.1f}%;background:linear-gradient(90deg,#2F6B5E,#D9A441);animation-delay:.2s"></i></div>'
            f'</div></div>',
            unsafe_allow_html=True
        )


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

PAGES = {
    "📊  Overview": "Overview Dashboard",
    "📱  SMS Detection": "SMS Spam Detection",
    "📧  Email Detection": "Corporate Email Detection",
    "🕘  History": "Prediction History",
    "📈  Model Performance": "Model Performance",
}

with st.sidebar:
    st.markdown("""
    <div class="brand">
        <div class="logo">🛡️</div>
        <div class="name">SpamGuard <span>AI</span></div>
    </div>
    <div class="brand-line"></div>
    <div class="menu-label">MENU</div>
    """, unsafe_allow_html=True)
    page = PAGES[st.radio("Navigation", list(PAGES), label_visibility="collapsed")]
    st.markdown(
        '<div class="side-status"><i></i><span>Models loaded</span></div>',
        unsafe_allow_html=True
    )


# --------------------------------------------------
# 1. OVERVIEW DASHBOARD
# --------------------------------------------------

if page == "Overview Dashboard":

    page_header("Overview", "Dashboard", "Spam detection analytics for SMS and corporate email")

    history = st.session_state.history

    total = len(history)
    spam_count = sum(1 for item in history if item["Prediction"] == "Spam")
    ham_count = total - spam_count
    sms_count = sum(1 for item in history if item["Dataset"] == "SMS")
    email_count = sum(1 for item in history if item["Dataset"] == "Enron")
    spam_rate = spam_count / total * 100 if total else 0

    top_l, top_r = st.columns([1, 1.9], gap="large")

    with top_l:
        with st.container(border=True):
            sec("Spam Rate", f"{spam_count}/{total}")
            st.markdown(ring(spam_rate, "#B5483A" if total else "#2F6B5E", "of messages"), unsafe_allow_html=True)
            st.write("")

    with top_r:
        a, b = st.columns(2)
        a.markdown(kpi("🎯", "Predictions", num(total), "#2F6B5E", 0.05), unsafe_allow_html=True)
        b.markdown(kpi("📨", "SMS / Email", f"{num(sms_count)} / {num(email_count)}", "#C8643B", 0.12), unsafe_allow_html=True)
        st.write("")
        c, d = st.columns(2)
        c.markdown(kpi("🚨", "Spam", num(spam_count), "#B5483A", 0.19), unsafe_allow_html=True)
        d.markdown(kpi("✅", "Ham", num(ham_count), "#4F8A5B", 0.26), unsafe_allow_html=True)

    st.write("")
    left, right = st.columns([1.15, 1], gap="large")

    with left:
        with st.container(border=True):
            sec("Detection Breakdown")
            if total:
                def count(ds, pred):
                    return sum(1 for x in history if x["Dataset"] == ds and x["Prediction"] == pred)

                labels = ["Corporate Email", "SMS"]
                spam_vals = [count("Enron", "Spam"), count("SMS", "Spam")]
                ham_vals = [count("Enron", "Ham"), count("SMS", "Ham")]

                fig = go.Figure()
                fig.add_bar(y=labels, x=spam_vals, name="Spam", orientation="h",
                            marker=dict(color="#B5483A", cornerradius=6), text=spam_vals,
                            textposition="inside", textfont=dict(color="#FFFFFF", family="Fraunces"))
                fig.add_bar(y=labels, x=ham_vals, name="Ham", orientation="h",
                            marker=dict(color="#4F8A5B", cornerradius=6), text=ham_vals,
                            textposition="inside", textfont=dict(color="#FFFFFF", family="Fraunces"))
                style_fig(fig, 300)
                fig.update_layout(
                    barmode="stack", bargap=0.45,
                    xaxis=dict(gridcolor="#E8E0D3", zeroline=False),
                    yaxis=dict(title=None),
                    legend=dict(orientation="h", y=1.12, x=0, font=dict(color="#5C564C"))
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                empty("📭", "Make your first prediction to view analytics")

    with right:
        with st.container(border=True):
            sec("Recent Activity")
            if history:
                items = ""
                for item in history[:5]:
                    cls = "spam" if item["Prediction"] == "Spam" else "ham"
                    items += (
                        f'<div class="feed-item"><span class="dot {cls}"></span>'
                        f'<div class="fi-body"><div class="fi-msg">{html.escape(item["Message"])}</div>'
                        f'<div class="fi-meta">{html.escape(item["Dataset"])} · {html.escape(item["Date"])}</div></div>'
                        f'<div class="fi-conf">{item["Confidence"]:.1f}%</div></div>'
                    )
                st.markdown(items, unsafe_allow_html=True)
            else:
                empty("📭", "No activity yet")


# --------------------------------------------------
# 2. SMS SPAM DETECTION
# --------------------------------------------------

elif page == "SMS Spam Detection":

    page_header("Detection", "SMS Spam Detection", "Check whether an SMS message is Spam or Ham")

    col_in, col_out = st.columns(2, gap="large")

    with col_in:
        with st.container(border=True):
            sec("Message")
            message = st.text_area(
                "SMS Message",
                placeholder="Paste your SMS message here...",
                height=260,
                label_visibility="collapsed",
                key="sms_text"
            )
            b_analyze, b_clear = st.columns([3, 1])
            analyze = b_analyze.button("Analyze SMS", type="primary", use_container_width=True)
            b_clear.button("Clear", on_click=clear_sms, use_container_width=True, key="sms_clear")

            if analyze:
                if not message.strip():
                    st.warning("Please enter an SMS message.")
                else:
                    with st.spinner("Analyzing SMS..."):
                        run_analysis(message, "SMS")

    with col_out:
        render_result(st.session_state.last_result.get("SMS"))


# --------------------------------------------------
# 3. CORPORATE EMAIL DETECTION
# --------------------------------------------------

elif page == "Corporate Email Detection":

    page_header("Detection", "Corporate Email Detection", "Analyze email content with the trained Enron model")

    col_in, col_out = st.columns(2, gap="large")

    with col_in:
        with st.container(border=True):
            sec("Email")
            subject = st.text_input(
                "Email Subject",
                placeholder="Enter email subject...",
                key="email_subject"
            )
            body = st.text_area(
                "Email Body",
                placeholder="Paste the email body here...",
                height=190,
                key="email_body"
            )
            b_analyze, b_clear = st.columns([3, 1])
            analyze = b_analyze.button("Analyze Email", type="primary", use_container_width=True)
            b_clear.button("Clear", on_click=clear_email, use_container_width=True, key="email_clear")

            if analyze:
                if not subject.strip() and not body.strip():
                    st.warning("Please enter an email subject or body.")
                else:
                    with st.spinner("Analyzing corporate email..."):
                        run_analysis(subject + " " + body, "Enron")

    with col_out:
        render_result(st.session_state.last_result.get("Enron"))


# --------------------------------------------------
# 4. PREDICTION HISTORY
# --------------------------------------------------

elif page == "Prediction History":

    page_header("Records", "Prediction History", "Search, filter and export previous predictions")

    history = st.session_state.history

    if history:

        df = pd.DataFrame(history)

        with st.container(border=True):
            f1, f2, f3 = st.columns([2, 1, 1])
            search = f1.text_input("Search", placeholder="Search message text...")
            dataset_filter = f2.selectbox("Dataset", ["All", "SMS", "Enron"])
            result_filter = f3.selectbox("Result", ["All", "Spam", "Ham"])

        if search:
            df = df[df["Message"].str.contains(search, case=False, na=False, regex=False)]

        if dataset_filter != "All":
            df = df[df["Dataset"] == dataset_filter]

        if result_filter != "All":
            df = df[df["Prediction"] == result_filter]

        st.write("")
        with st.container(border=True):
            sec("Records", f"{len(df)} / {len(history)}")
            if len(df):
                render_table(df, HISTORY_FORMATTERS)
            else:
                empty("🔍", "No matching records")

        st.write("")
        b1, b2, _ = st.columns([1, 1, 2])
        b1.download_button(
            "⬇  Download CSV",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="spamguard_prediction_history.csv",
            mime="text/csv",
            use_container_width=True
        )
        if b2.button("🗑  Clear History", use_container_width=True):
            st.session_state.history = []
            st.rerun()

    else:
        with st.container(border=True):
            empty("📭", "No prediction history yet")


# --------------------------------------------------
# 5. MODEL PERFORMANCE
# --------------------------------------------------

elif page == "Model Performance":

    page_header("Evaluation", "Model Performance", "Final test-set results from the research notebook")

    performance = pd.DataFrame([
        {
            "Dataset": "SMS",
            "Model": "BoW + Logistic Regression",
            "Accuracy": 98.07,
            "Macro-F1": 95.44
        },
        {
            "Dataset": "Enron",
            "Model": "Unigram TF-IDF + Logistic Regression",
            "Accuracy": 98.33,
            "Macro-F1": 98.33
        }
    ])

    k1, k2, k3, k4 = st.columns(4)
    k1.markdown(kpi("📱", "SMS Accuracy", pct(98.07), "#2F6B5E", 0.05), unsafe_allow_html=True)
    k2.markdown(kpi("📱", "SMS Macro-F1", pct(95.44), "#D9A441", 0.12), unsafe_allow_html=True)
    k3.markdown(kpi("📧", "Enron Accuracy", pct(98.33), "#4F8A5B", 0.19), unsafe_allow_html=True)
    k4.markdown(kpi("📧", "Enron Macro-F1", pct(98.33), "#C8643B", 0.26), unsafe_allow_html=True)

    st.write("")
    left, right = st.columns([1.25, 1], gap="large")

    with left:
        with st.container(border=True):
            sec("Accuracy vs Macro-F1")
            fig = go.Figure()
            for metric, color in (("Accuracy", "#2F6B5E"), ("Macro-F1", "#C8643B")):
                fig.add_bar(
                    x=performance["Dataset"], y=performance[metric], name=metric,
                    marker=dict(color=color, cornerradius=8),
                    text=performance[metric], texttemplate="%{text:.2f}%", textposition="outside",
                    textfont=dict(color="#2B2A28", family="Fraunces", size=12)
                )
            style_fig(fig, 420)
            fig.update_layout(
                barmode="group", bargap=0.35,
                yaxis=dict(range=[0, 112], gridcolor="#E8E0D3", tickvals=[0, 25, 50, 75, 100], title=None),
                xaxis=dict(title=None),
                legend=dict(orientation="h", y=1.08, x=0, font=dict(color="#5C564C"))
            )
            st.plotly_chart(fig, use_container_width=True)

    with right:
        with st.container(border=True):
            sec("SMS Spam Collection")
            st.markdown(
                '<div class="spec"><b>Representation</b><span class="tag">Bag of Words</span><br>'
                '<b>Classifier</b><span class="tag">Logistic Regression</span><br>'
                '<b>Regularization</b><span class="tag">C = 100</span></div>',
                unsafe_allow_html=True
            )

        st.write("")
        with st.container(border=True):
            sec("Enron Corporate Email")
            st.markdown(
                '<div class="spec"><b>Representation</b><span class="tag">Unigram TF-IDF</span><br>'
                '<b>Classifier</b><span class="tag">Logistic Regression</span><br>'
                '<b>Regularization</b><span class="tag">C = 10</span></div>',
                unsafe_allow_html=True
            )

    st.caption(
        "Evaluation: stratified 70/15/15 train, validation and test split. "
        "These are offline test-set results, not live prediction accuracy."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown(
    '<div class="footer">Developed by <b>MD SHAKIB HASAN SHAFIN</b>'
    '<span class="dot">•</span>© 2026 SpamGuard AI</div>',
    unsafe_allow_html=True
)