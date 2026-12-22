"""FairHire UI kit: one-hue (slate-blue) monochrome theme, fonts, icons, components.

All dynamic text is HTML-escaped before it reaches st.markdown(unsafe_allow_html=True).
Meaning is never carried by colour alone: every status also has an icon and a label.
"""
import re
from html import escape as e

import streamlit as st

# ── Icons (24x24, stroke-based, Lucide-style geometry) ─────────────────────────
_ICONS = {
    "dashboard": '<rect x="3" y="3" width="7" height="9" rx="1.5"/><rect x="14" y="3" width="7" height="5" rx="1.5"/><rect x="14" y="12" width="7" height="9" rx="1.5"/><rect x="3" y="16" width="7" height="5" rx="1.5"/>',
    "briefcase": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
    "user-check": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="m16 11 2 2 4-4"/>',
    "upload": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m17 8-5-5-5 5"/><path d="M12 3v12"/>',
    "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>',
    "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "x": '<path d="M18 6 6 18M6 6l12 12"/>',
    "alert": '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"/><path d="M12 9v4M12 17h.01"/>',
    "file": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7z"/><path d="M14 2v4a2 2 0 0 0 2 2h4M10 9H8M16 13H8M16 17H8"/>',
    "bars": '<path d="M12 20V10M18 20V4M6 20v-4"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
    "inbox": '<path d="M22 12h-6l-2 3h-4l-2-3H2"/><path d="M5.45 5.11 2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.45-6.89A2 2 0 0 0 16.76 4H7.24a2 2 0 0 0-1.79 1.11z"/>',
    "send": '<path d="m22 2-7 20-4-9-9-4z"/><path d="M22 2 11 13"/>',
    "lock": '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
}


def icon(name: str, size: int = 18, stroke: float = 1.9) -> str:
    return (
        f'<svg class="ic" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
        f'stroke="currentColor" stroke-width="{stroke}" stroke-linecap="round" '
        f'stroke-linejoin="round" aria-hidden="true">{_ICONS[name]}</svg>'
    )


def _h(s: str) -> str:
    """Collapse template whitespace so Markdown never treats indentation as a code block."""
    return re.sub(r"\n\s*", "", s).strip()


def render(html: str) -> None:
    st.markdown(_h(html), unsafe_allow_html=True)


# ── Theme ───────────────────────────────────────────────────────────────────────
CSS = """
@import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,600;12..96,700&family=Instrument+Sans:wght@400;500;600;700&display=swap');

:root{
  --ink:#101820; --deep:#1E2B38; --slate:#3D4F61; --steel:#6C7F92;
  --mist:#AEBBC7; --fog:#DDE4EA; --haze:#EBF0F4; --paper:#F2F5F7; --white:#FFFFFF;
  --display:'Bricolage Grotesque','Instrument Sans',system-ui,sans-serif;
  --body:'Instrument Sans',system-ui,-apple-system,'Segoe UI',sans-serif;
}

/* base */
html, body, [data-testid="stAppViewContainer"], .stApp{
  background:var(--paper) !important; color:var(--ink); font-family:var(--body);
}
[data-testid="stHeader"]{background:transparent !important;}
#MainMenu, footer, [data-testid="stToolbar"], [data-testid="stDecoration"]{display:none !important;}
.block-container{max-width:1180px; padding:1.6rem 1.5rem 4rem !important;}
h1,h2,h3,h4{font-family:var(--display) !important; letter-spacing:-0.02em; color:var(--ink) !important; font-weight:600 !important;}
p, li, label, span, div{font-family:var(--body);}
.ic{display:inline-block; vertical-align:middle; flex:none;}
::selection{background:var(--ink); color:var(--white);}
:focus-visible{outline:2px solid var(--ink) !important; outline-offset:2px;}

/* hero */
.fh-hero{background:var(--ink); color:var(--white); border-radius:24px; padding:30px 34px 28px; margin-bottom:14px; position:relative; overflow:hidden;}
.fh-hero:after{content:""; position:absolute; right:-70px; top:-70px; width:260px; height:260px; border-radius:50%;
  background:radial-gradient(circle at 30% 30%, var(--slate), transparent 68%); opacity:.55; pointer-events:none;}
.fh-brand{display:flex; align-items:center; gap:14px; position:relative; z-index:1;}
.fh-brand svg{flex:none;}
.fh-word{font-family:var(--display); font-weight:700; font-size:2.05rem; letter-spacing:-0.03em; line-height:1;}
.fh-tag{color:var(--mist); font-size:1.02rem; margin:10px 0 0; max-width:60ch; position:relative; z-index:1; line-height:1.5;}
.fh-pipe{display:flex; align-items:flex-start; gap:0; margin-top:26px; position:relative; z-index:1; flex-wrap:wrap; row-gap:14px;}
.fh-stage{display:flex; align-items:center; gap:10px; opacity:0; animation:fhIn .5s ease forwards;}
.fh-stage:nth-child(1){animation-delay:.05s}.fh-stage:nth-child(2){animation-delay:.2s}
.fh-stage:nth-child(3){animation-delay:.35s}.fh-stage:nth-child(4){animation-delay:.5s}.fh-stage:nth-child(5){animation-delay:.65s}
.fh-dot{width:38px; height:38px; border-radius:12px; display:grid; place-items:center; background:var(--deep); color:var(--fog); border:1px solid var(--slate);}
.fh-stage.human .fh-dot{background:var(--white); color:var(--ink); border-color:var(--white); border-radius:50%;}
.fh-stage b{display:block; font-size:.9rem; font-weight:600; line-height:1.2;}
.fh-stage small{display:block; color:var(--mist); font-size:.76rem; line-height:1.25;}
.fh-link{width:28px; height:1px; background:var(--slate); margin:0 12px; align-self:center; flex:none;}
@keyframes fhIn{from{opacity:0; transform:translateY(6px)}to{opacity:1; transform:none}}
@media (prefers-reduced-motion:reduce){.fh-stage{animation:none; opacity:1}}

/* notice */
.fh-notice{display:flex; gap:12px; align-items:flex-start; background:var(--white); border:1px solid var(--fog); border-radius:14px;
  padding:12px 16px; color:var(--slate); font-size:.9rem; line-height:1.5; margin-bottom:6px;}
.fh-notice .ic{color:var(--ink); margin-top:2px;}

/* tabs as a segmented nav (works with both BaseWeb and react-aria tab markup) */
[role="tablist"]{background:var(--white) !important; border:1px solid var(--fog) !important; border-radius:16px !important; padding:5px !important; gap:4px !important; margin:14px 0 8px !important; flex-wrap:wrap; box-shadow:none !important;}
[role="tab"]{height:42px; border-radius:11px !important; padding:0 13px !important; background:transparent !important; color:var(--slate) !important; font-weight:600; transition:background .15s,color .15s; border:0 !important; margin:0 !important;}
[role="tab"] *{color:inherit !important;}
[role="tab"] p{font-family:var(--body) !important; font-size:.9rem !important; white-space:nowrap;}
[role="tab"] [role="img"]{font-size:1.15rem !important; vertical-align:middle;}
[role="tab"] [data-testid="stMarkdownContainer"], [role="tab"] [data-testid="stMarkdownContainer"] p{display:flex; align-items:center; gap:7px; margin:0 !important;}
[role="tab"], [role="tab"] *{border-bottom:0 !important; box-shadow:none !important; background-image:none !important; text-decoration:none !important;}
[role="tab"]:hover{background:var(--haze) !important; color:var(--ink) !important;}
[role="tab"][aria-selected="true"]{background:var(--ink) !important; color:var(--white) !important;}
[role="tab"]::after, [role="tab"]::before{display:none !important;}
[data-baseweb="tab-highlight"], [data-baseweb="tab-border"], [role="tablist"] > [aria-hidden="true"], [data-testid="stTabsIndicator"]{display:none !important;}
[role="tablist"]::after, [class*="SelectionIndicator"]{display:none !important;}
[role="tablist"] [role="tab"] ~ div:not([role]), [role="tablist"] > div:not([role="tab"]){display:none !important;}
[role="tab"][aria-selected="true"]{border-bottom:0 !important; box-shadow:none !important;}
[role="tabpanel"]{padding-top:14px !important;}

/* section header */
.fh-sec{display:flex; align-items:center; gap:14px; margin:6px 0 18px;}
.fh-sec .badge{width:44px; height:44px; border-radius:14px; background:var(--ink); color:var(--white); display:grid; place-items:center;}
.fh-sec h2{font-size:1.5rem; margin:0; line-height:1.15;}
.fh-sec p{margin:3px 0 0; color:var(--steel); font-size:.93rem;}
.fh-h3{font-family:var(--display); font-size:1.15rem; font-weight:600; letter-spacing:-0.02em; margin:26px 0 12px; display:flex; align-items:center; gap:10px;}
.fh-h3 .ic{color:var(--steel);}

/* cards */
.fh-card{background:var(--white); border:1px solid var(--fog); border-radius:18px; padding:20px 22px;}
.fh-card.tight{padding:14px 16px; border-radius:14px;}
.fh-stats{display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:12px; margin-bottom:6px;}
@media (max-width:900px){.fh-stats{grid-template-columns:repeat(2,minmax(0,1fr));}}
.fh-stat{border-radius:18px; padding:18px 20px; display:flex; flex-direction:column; gap:14px; border:1px solid transparent;}
.fh-stat .top{display:flex; justify-content:space-between; align-items:center; font-weight:600; font-size:.9rem;}
.fh-stat .num{font-family:var(--display); font-size:2.6rem; font-weight:700; letter-spacing:-0.04em; line-height:1;}
.fh-stat.t1{background:var(--ink); color:var(--white);}
.fh-stat.t1 .top{color:var(--mist);}
.fh-stat.t2{background:var(--slate); color:var(--white);}
.fh-stat.t2 .top{color:var(--fog);}
.fh-stat.t3{background:var(--mist); color:var(--ink);}
.fh-stat.t3 .top{color:var(--deep);}
.fh-stat.t4{background:var(--white); color:var(--ink); border-color:var(--fog);}
.fh-stat.t4 .top{color:var(--steel);}

/* candidate rows */
.fh-row{display:flex; align-items:center; gap:14px; background:var(--white); border:1px solid var(--fog); border-radius:14px; padding:12px 14px; margin-bottom:8px;}
.fh-score{width:52px; height:52px; border-radius:13px; display:grid; place-items:center; font-family:var(--display); font-weight:700; font-size:1.15rem; letter-spacing:-0.02em; flex:none;}
.fh-score.hi{background:var(--ink); color:var(--white);}
.fh-score.mid{background:var(--mist); color:var(--ink);}
.fh-score.lo{background:var(--fog); color:var(--slate);}
.fh-row .who{flex:1; min-width:0;}
.fh-row .who b{display:block; font-weight:600; font-size:.98rem; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;}
.fh-row .who span{display:block; color:var(--steel); font-size:.84rem; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;}

/* pills & chips */
.fh-pill{display:inline-flex; align-items:center; gap:6px; border-radius:999px; padding:4px 11px; font-size:.8rem; font-weight:600; white-space:nowrap;}
.fh-pill.solid{background:var(--ink); color:var(--white);}
.fh-pill.soft{background:var(--haze); color:var(--slate);}
.fh-pill.line{border:1px solid var(--mist); color:var(--slate); background:var(--white);}
.fh-chips{display:flex; flex-wrap:wrap; gap:7px;}
.fh-chip{display:inline-flex; align-items:center; gap:6px; border-radius:9px; padding:5px 11px; font-size:.86rem; font-weight:500;}
.fh-chip.match{background:var(--ink); color:var(--white);}
.fh-chip.extra{background:var(--haze); color:var(--slate);}
.fh-chip.miss{border:1.5px dashed var(--steel); color:var(--slate); background:transparent;}
.fh-legend{display:flex; gap:16px; flex-wrap:wrap; margin-top:12px; color:var(--steel); font-size:.8rem;}
.fh-legend i{display:inline-block; width:10px; height:10px; border-radius:3px; margin-right:6px; vertical-align:-1px;}

/* detail */
.fh-detail{display:grid; grid-template-columns:auto 1fr; gap:26px; align-items:center;}
@media (max-width:700px){.fh-detail{grid-template-columns:1fr;}}
.fh-ring{position:relative; width:132px; height:132px;}
.fh-ring svg{transform:rotate(-90deg);}
.fh-ring .c{position:absolute; inset:0; display:grid; place-content:center; text-align:center;}
.fh-ring .c b{font-family:var(--display); font-size:2.3rem; font-weight:700; letter-spacing:-0.04em; line-height:1;}
.fh-ring .c span{font-size:.78rem; color:var(--steel); margin-top:3px;}
.fh-meta{display:flex; gap:8px; flex-wrap:wrap; margin-bottom:14px; align-items:center;}
.fh-meter{margin:10px 0;}
.fh-meter .lab{display:flex; justify-content:space-between; font-size:.86rem; font-weight:600; color:var(--slate); margin-bottom:6px;}
.fh-meter .track{height:9px; border-radius:99px; background:var(--haze); overflow:hidden;}
.fh-meter .fill{height:100%; border-radius:99px;}
.fh-facts{display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:10px; margin:16px 0;}
@media (max-width:700px){.fh-facts{grid-template-columns:1fr;}}
.fh-fact{background:var(--haze); border-radius:12px; padding:11px 13px;}
.fh-fact span{display:block; color:var(--steel); font-size:.78rem; margin-bottom:2px;}
.fh-fact b{font-weight:600; font-size:.95rem;}
.fh-list{list-style:none; padding:0; margin:0; display:flex; flex-direction:column; gap:9px;}
.fh-list li{display:flex; gap:10px; align-items:flex-start; font-size:.93rem; line-height:1.45; color:var(--deep);}
.fh-list .mk{width:22px; height:22px; border-radius:50%; display:grid; place-items:center; flex:none; margin-top:1px;}
.fh-list .mk.ok{background:var(--ink); color:var(--white);}
.fh-list .mk.gap{border:1.5px dashed var(--steel); color:var(--slate);}
.fh-list .mk.dot{background:var(--haze); color:var(--slate);}
.fh-sub{font-weight:600; font-size:.9rem; color:var(--steel); margin:18px 0 9px;}
.fh-prose{font-size:.96rem; line-height:1.6; color:var(--deep); max-width:68ch;}

/* fairness */
.fh-fair{display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:12px;}
@media (max-width:900px){.fh-fair{grid-template-columns:1fr;}}
.fh-test{background:var(--white); border:1px solid var(--fog); border-radius:16px; padding:16px 18px;}
.fh-test .hd{display:flex; align-items:center; gap:10px; font-weight:600; margin-bottom:10px;}
.fh-test .st{width:30px; height:30px; border-radius:50%; display:grid; place-items:center; flex:none;}
.fh-test .st.pass{background:var(--ink); color:var(--white);}
.fh-test .st.review{background:var(--white); color:var(--ink); border:2px solid var(--ink);}
.fh-test p{margin:0 0 12px; color:var(--slate); font-size:.88rem; line-height:1.45;}
.fh-test .nums{display:flex; gap:8px;}
.fh-test .nums div{flex:1; background:var(--haze); border-radius:10px; padding:8px 10px;}
.fh-test .nums span{display:block; font-size:.74rem; color:var(--steel);}
.fh-test .nums b{font-family:var(--display); font-size:1.1rem; letter-spacing:-0.02em; white-space:nowrap;}
.fh-verdict{background:var(--deep); color:var(--white); border-radius:16px; padding:18px 22px; margin:12px 0 18px; display:flex; gap:14px;}
.fh-verdict .ic{color:var(--mist); margin-top:2px;}
.fh-verdict b{display:block; margin-bottom:4px;}
.fh-verdict p{margin:0; color:var(--fog); font-size:.93rem; line-height:1.55;}
.fh-note{color:var(--steel); font-size:.82rem; line-height:1.5; margin:12px 2px 0; max-width:90ch;}

/* empty */
.fh-empty{border:1.5px dashed var(--mist); border-radius:18px; padding:34px 20px; text-align:center; color:var(--steel); background:rgba(255,255,255,.5);}
.fh-empty .ic{color:var(--steel); margin-bottom:8px;}
.fh-empty b{display:block; color:var(--ink); font-size:1.02rem; margin-bottom:4px;}
.fh-empty span{font-size:.9rem;}

/* slot card */
.fh-slot{background:var(--ink); color:var(--white); border-radius:18px; padding:20px 22px; display:flex; gap:16px; align-items:flex-start; margin:14px 0;}
.fh-slot .badge{width:46px; height:46px; border-radius:13px; background:var(--deep); display:grid; place-items:center; flex:none; color:var(--fog);}
.fh-slot small{color:var(--mist); font-size:.82rem;}
.fh-slot b{display:block; font-family:var(--display); font-size:1.4rem; letter-spacing:-0.02em; margin:2px 0 6px;}
.fh-slot p{margin:0; color:var(--fog); font-size:.92rem; line-height:1.5;}

/* approval steps */
.fh-steps{display:flex; align-items:center; gap:0; margin:4px 0 4px; flex-wrap:wrap; row-gap:8px;}
.fh-step{display:flex; align-items:center; gap:8px; font-size:.86rem; font-weight:600; color:var(--steel);}
.fh-step .n{width:24px; height:24px; border-radius:50%; display:grid; place-items:center; border:1.5px solid var(--mist); background:var(--white);}
.fh-step.done{color:var(--ink);} .fh-step.done .n{background:var(--ink); border-color:var(--ink); color:var(--white);}
.fh-step.now{color:var(--ink);} .fh-step.now .n{border:2px solid var(--ink); color:var(--ink);}
.fh-step-line{width:34px; height:2px; background:var(--fog); margin:0 10px; flex:none;}
.fh-step-line.done{background:var(--ink);}
.fh-iv-head{display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap; margin-bottom:10px;}
.fh-iv-head b{font-family:var(--display); font-size:1.08rem; letter-spacing:-0.02em;}
.fh-iv-head span{color:var(--steel); font-size:.86rem; display:block;}
.fh-kv{display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:10px; margin:12px 0 4px;}
@media (max-width:700px){.fh-kv{grid-template-columns:1fr;}}

/* Streamlit widgets */
[data-testid="stVerticalBlockBorderWrapper"]:has(.fh-iv-head),
div[data-testid="stForm"], [data-testid="stExpander"], [data-testid="stStatus"]{
  background:var(--white) !important; border:1px solid var(--fog) !important; border-radius:18px !important;}
div[data-testid="stForm"]{padding:22px 24px !important;}
label, [data-testid="stWidgetLabel"] p{font-weight:600 !important; color:var(--slate) !important; font-size:.9rem !important;}
[data-baseweb="input"], [data-baseweb="base-input"], [data-baseweb="textarea"], [data-baseweb="select"] > div{
  background:var(--white) !important; border:1px solid var(--mist) !important; border-radius:12px !important;}
[data-baseweb="input"] > div, [data-baseweb="select"] > div > div{background:transparent !important;}
[data-baseweb="base-input"]{border:0 !important;}
[data-baseweb="input"]:focus-within, [data-baseweb="textarea"]:focus-within, [data-baseweb="select"] > div:focus-within{
  border-color:var(--ink) !important; box-shadow:0 0 0 3px var(--fog) !important;}
[data-baseweb="input"] input, [data-baseweb="textarea"] textarea{background:transparent !important; color:var(--ink) !important; font-family:var(--body) !important;}
[data-testid="stNumberInput"] button{background:var(--haze) !important; color:var(--ink) !important;}
[data-testid="stFileUploaderDropzone"]{background:var(--white) !important; border:1.5px dashed var(--steel) !important; border-radius:18px !important; padding:26px !important;}
[data-testid="stFileUploaderDropzone"]:hover{border-color:var(--ink) !important; background:var(--haze) !important;}
[data-testid="stFileUploaderFile"]{background:var(--white); border-radius:12px;}

.stButton > button, .stFormSubmitButton > button, .stDownloadButton > button{
  border-radius:12px !important; font-weight:600 !important; padding:.55rem 1.15rem !important; font-family:var(--body) !important;
  background:var(--white) !important; color:var(--ink) !important; border:1px solid var(--mist) !important; transition:background .15s,border-color .15s;}
.stButton > button:hover, .stFormSubmitButton > button:hover{border-color:var(--ink) !important; background:var(--haze) !important;}
.stButton > button[kind="primary"], .stFormSubmitButton > button[kind="primary"],
button[data-testid="stBaseButton-primary"], button[data-testid="stBaseButton-primaryFormSubmit"]{
  background:var(--ink) !important; color:var(--white) !important; border:1px solid var(--ink) !important;}
.stButton > button[kind="primary"]:hover, .stFormSubmitButton > button[kind="primary"]:hover,
button[data-testid="stBaseButton-primary"]:hover, button[data-testid="stBaseButton-primaryFormSubmit"]:hover{background:var(--slate) !important; border-color:var(--slate) !important;}
.stButton > button *, .stFormSubmitButton > button *{color:inherit !important;}
.stButton > button:disabled, .stFormSubmitButton > button:disabled{background:var(--haze) !important; color:var(--steel) !important; border-color:var(--fog) !important; cursor:not-allowed;}

[data-testid="stAlert"]{border-radius:14px !important; border:1px solid var(--fog) !important; background:var(--white) !important; color:var(--ink) !important;}
[data-testid="stAlert"] > div, [data-testid="stAlertContainer"]{background:transparent !important;}
[data-testid="stAlert"] *{color:var(--ink) !important;}
[data-testid="stAlert"] svg{fill:var(--ink) !important;}
[data-testid="stAlert"]:has([data-testid="stAlertContentSuccess"]){border-left:5px solid var(--steel) !important;}
[data-testid="stAlert"]:has([data-testid="stAlertContentWarning"]){border-left:5px solid var(--slate) !important;}
[data-testid="stAlert"]:has([data-testid="stAlertContentError"]){border-left:5px solid var(--ink) !important; background:var(--haze) !important;}
[data-testid="stAlert"]:has([data-testid="stAlertContentInfo"]){border-left:5px solid var(--mist) !important;}
[data-testid="stCheckbox"] label span{color:var(--slate) !important; font-weight:500 !important;}
[data-testid="stCheckbox"] [data-baseweb="checkbox"] > span:first-child{border-color:var(--ink) !important;}
[data-testid="stCheckbox"] input:checked + div, [data-testid="stCheckbox"] [aria-checked="true"] > span:first-child{background:var(--ink) !important;}
[data-testid="stCaptionContainer"], .stCaption{color:var(--steel) !important;}
hr{border-color:var(--fog) !important;}
"""

_MARK = (
    '<svg width="40" height="40" viewBox="0 0 40 40" fill="none" aria-hidden="true">'
    '<circle cx="15" cy="20" r="11" stroke="#F2F5F7" stroke-width="2.6"/>'
    '<circle cx="25" cy="20" r="11" stroke="#AEBBC7" stroke-width="2.6"/>'
    '<path d="M20 11.2a11 11 0 0 1 0 17.6 11 11 0 0 1 0-17.6z" fill="#F2F5F7"/></svg>'
)


def inject_theme() -> None:
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)


# ── Components ──────────────────────────────────────────────────────────────────
def hero() -> None:
    stages = [
        ("file", "Extract", "Reads the CV"),
        ("bars", "Screen", "Scores job fit"),
        ("shield", "Audit", "Tests fairness"),
        ("calendar", "Schedule", "Proposes a slot"),
        ("user-check", "You approve", "Nothing sends without you"),
    ]
    parts = []
    for i, (ic, title, sub) in enumerate(stages):
        if i:
            parts.append('<div class="fh-link"></div>')
        cls = "fh-stage human" if i == len(stages) - 1 else "fh-stage"
        parts.append(
            f'<div class="{cls}"><div class="fh-dot">{icon(ic, 18)}</div>'
            f'<div><b>{e(title)}</b><small>{e(sub)}</small></div></div>'
        )
    render(
        f"""<div class="fh-hero">
        <div class="fh-brand">{_MARK}<div class="fh-word">FairHire</div></div>
        <p class="fh-tag">Screen CVs on skills and experience, check the result for bias, and coordinate interviews, with a person making every final call.</p>
        <div class="fh-pipe">{''.join(parts)}</div></div>"""
    )


def notice(text: str, ic: str = "info") -> None:
    render(f'<div class="fh-notice">{icon(ic, 18)}<div>{e(text)}</div></div>')


def section(title: str, sub: str, ic: str) -> None:
    render(
        f'<div class="fh-sec"><div class="badge">{icon(ic, 22)}</div>'
        f'<div><h2>{e(title)}</h2><p>{e(sub)}</p></div></div>'
    )


def h3(text: str, ic: str | None = None) -> None:
    render(f'<div class="fh-h3">{icon(ic, 18) if ic else ""}{e(text)}</div>')


def stats(items) -> None:
    """items: list of (label, value, icon_name). Each card uses a different tone of the same hue."""
    cards = "".join(
        f'<div class="fh-stat t{i + 1}"><div class="top"><span>{e(label)}</span>{icon(ic, 20)}</div>'
        f'<div class="num">{e(str(val))}</div></div>'
        for i, (label, val, ic) in enumerate(items)
    )
    render(f'<div class="fh-stats">{cards}</div>')


def empty(ic: str, title: str, hint: str) -> None:
    render(f'<div class="fh-empty">{icon(ic, 30)}<b>{e(title)}</b><span>{e(hint)}</span></div>')


def _band(score: float) -> str:
    return "hi" if score >= 70 else "mid" if score >= 40 else "lo"


def band_label(score: float) -> str:
    return "Strong match" if score >= 70 else "Partial match" if score >= 40 else "Weak match"


def candidate_row(code, name, job, score, status) -> str:
    return (
        f'<div class="fh-row"><div class="fh-score {_band(score)}">{score:g}</div>'
        f'<div class="who"><b>{e(code)}</b><span>{e(name or "Name not found")} · {e(job)}</span></div>'
        f'<span class="fh-pill soft">{icon("check", 13, 2.4)}{e(status or "Reviewed")}</span></div>'
    )


def ring(score: float) -> str:
    c = 2 * 3.14159 * 54
    off = c * (1 - max(0, min(score, 100)) / 100)
    return (
        '<div class="fh-ring"><svg width="132" height="132" viewBox="0 0 132 132">'
        '<circle cx="66" cy="66" r="54" fill="none" stroke="#EBF0F4" stroke-width="12"/>'
        f'<circle cx="66" cy="66" r="54" fill="none" stroke="#101820" stroke-width="12" stroke-linecap="round" '
        f'stroke-dasharray="{c:.1f}" stroke-dashoffset="{off:.1f}"/></svg>'
        f'<div class="c"><b>{score:g}</b><span>out of 100</span></div></div>'
    )


def meter(label: str, pct: float, weight: int, color: str) -> str:
    return (
        f'<div class="fh-meter"><div class="lab"><span>{e(label)} <span style="font-weight:500;color:var(--steel)">'
        f'(counts for {weight}%)</span></span><span>{pct:g}%</span></div>'
        f'<div class="track"><div class="fill" style="width:{max(0, min(pct, 100))}%;background:{color}"></div></div></div>'
    )


def skill_chips(candidate_skills, required_skills) -> str:
    req = {s.strip().lower(): s.strip() for s in required_skills if s.strip()}
    have = {s.strip().lower(): s.strip() for s in candidate_skills if s.strip()}
    out = []
    for k, label in req.items():
        if k in have:
            out.append(f'<span class="fh-chip match">{icon("check", 13, 2.6)}{e(label)}</span>')
    for k, label in req.items():
        if k not in have:
            out.append(f'<span class="fh-chip miss">{icon("x", 13, 2.4)}{e(label)}</span>')
    for k, label in have.items():
        if k not in req:
            out.append(f'<span class="fh-chip extra">{e(label)}</span>')
    if not out:
        return '<span class="fh-pill line">No skills stated</span>'
    legend = (
        '<div class="fh-legend"><span><i style="background:var(--ink)"></i>Required, found</span>'
        '<span><i style="border:1.5px dashed var(--steel)"></i>Required, not found</span>'
        '<span><i style="background:var(--haze);border:1px solid var(--mist)"></i>Additional</span></div>'
    )
    return f'<div class="fh-chips">{"".join(out)}</div>{legend}'


def plain_chips(items, cls="line") -> str:
    if not items:
        return ""
    return '<div class="fh-chips">' + "".join(f'<span class="fh-pill {cls}">{e(str(i))}</span>' for i in items) + "</div>"


def bullet_list(items, kind="dot") -> str:
    glyph = {"ok": icon("check", 13, 2.8), "gap": icon("alert", 12, 2.2), "dot": icon("check", 12, 2.4)}[kind]
    if not items:
        return '<span style="color:var(--steel);font-size:.9rem">None listed</span>'
    lis = "".join(f'<li><span class="mk {kind}">{glyph}</span><span>{e(str(i))}</span></li>' for i in items)
    return f'<ul class="fh-list">{lis}</ul>'


def fact(label: str, value: str) -> str:
    return f'<div class="fh-fact"><span>{e(label)}</span><b>{e(value)}</b></div>'


def fairness_card(t: dict) -> str:
    ok = bool(t.get("anonymized_input_identical"))
    base, var = t.get("baseline_score"), t.get("variant_score")
    diff = t.get("difference")
    fmt = lambda v: "n/a" if v is None else f"{v:.1f}"
    glyph = icon("check", 16, 2.8) if ok else icon("alert", 15, 2.2)
    return (
        f'<div class="fh-test"><div class="hd"><span class="st {"pass" if ok else "review"}">{glyph}</span>'
        f'{e(t.get("test", "Test"))}</div><p>{e(t.get("status", ""))}</p>'
        f'<div class="nums"><div><span>Original</span><b>{fmt(base)}</b></div>'
        f'<div><span>Variation</span><b>{fmt(var)}</b></div>'
        f'<div><span>Difference</span><b>{fmt(diff)}</b></div></div></div>'
    )


def steps(approved: bool, sent: bool) -> str:
    def step(label, state, glyph):
        mark = icon("check", 13, 2.8) if state == "done" else glyph
        return f'<div class="fh-step {state}"><span class="n">{mark}</span>{e(label)}</div>'

    s1 = step("Proposed", "done", "")
    s2 = step("Approved", "done" if approved else "now", icon("user-check", 13, 2.2))
    s3 = step("Email sent", "done" if sent else ("now" if approved else "todo"), icon("send", 12, 2.2))
    l1 = f'<div class="fh-step-line {"done" if approved else ""}"></div>'
    l2 = f'<div class="fh-step-line {"done" if sent else ""}"></div>'
    return f'<div class="fh-steps">{s1}{l1}{s2}{l2}{s3}</div>'
