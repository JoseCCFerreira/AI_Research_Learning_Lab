from __future__ import annotations
import streamlit as st

def setup_page(title: str = 'AI Research Learning Lab') -> None:
    st.set_page_config(page_title=title, layout='wide', page_icon='AI')
    st.markdown("""
    <style>
    .stApp { background: linear-gradient(135deg,#dbeafe 0%,#f8fafc 44%,#dcfce7 100%); color:#0f172a; }
    section[data-testid="stSidebar"] { background:#0f172a; border-right:1px solid rgba(255,255,255,.16); }
    section[data-testid="stSidebar"] * { color:#f8fafc !important; }
    h1,h2,h3,h4 { color:#0f172a; letter-spacing:0; font-weight:850; }
    p,li,label,span,div { letter-spacing:0; }
    div[data-testid="stMetric"] { background:#fff; border:1px solid #94a3b8; border-left:6px solid #1d4ed8; border-radius:10px; padding:16px; box-shadow:0 10px 24px rgba(15,23,42,.12); }
    div[data-testid="stMetric"] label, div[data-testid="stMetric"] [data-testid="stMetricValue"] { color:#0f172a !important; }
    .card { background:#fff; border:1px solid #94a3b8; border-radius:10px; padding:16px; margin-bottom:12px; box-shadow:0 10px 24px rgba(15,23,42,.10); color:#0f172a; }
    .card strong { color:#1d4ed8; }
    .note { background:#fffbeb; border:1px solid #f59e0b; border-left:6px solid #b45309; border-radius:10px; padding:14px; color:#78350f; margin:12px 0; }
    code { background:#e2e8f0 !important; color:#0f172a !important; border:1px solid #94a3b8; border-radius:6px; padding:2px 6px; }
    div[data-testid="stDataFrame"] { border:1px solid #94a3b8; border-radius:10px; overflow:hidden; }
    </style>
    """, unsafe_allow_html=True)

def card(title: str, body: str) -> None:
    st.markdown(f"<div class='card'><strong>{title}</strong><br>{body}</div>", unsafe_allow_html=True)

def note(body: str) -> None:
    st.markdown(f"<div class='note'>{body}</div>", unsafe_allow_html=True)

def metric_row(items):
    cols = st.columns(len(items))
    for col, (label, value, delta) in zip(cols, items):
        col.metric(label, value, delta)
