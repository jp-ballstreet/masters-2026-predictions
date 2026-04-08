"""
⛳ Masters 2026 — Ball Street Predictions
"""

import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path

# ─── MANUAL WATCHLISTS ───────────────────────────────────────────────────────
INJURY_WATCH = {
    "Morikawa, Collin": "Dealing with a back injury — monitor status before wagering",
}
CEREMONIAL = {
    "Couples, Fred", "Olazabal, Jose Maria", "Watson, Bubba",
    "Cabrera, Angel", "Schwartzel, Charl", "Weir, Mike", "Immelman, Trevor",
}

st.set_page_config(page_title="Masters 2026 — Ball Street Predictions", page_icon="⛳", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700;900&family=Source+Sans+3:wght@300;400;500;600&display=swap');
    .stApp { background-color: #0a1a0a; }
    .main .block-container { max-width: 1100px; padding-top: 2rem; }
    section[data-testid="stSidebar"] { display: none !important; }
    h1,h2,h3 { font-family:'Playfair Display',Georgia,serif !important; }
    p,span,div,td,th,li,label,input { font-family:'Source Sans 3',sans-serif !important; }
    .hero-title { font-family:'Playfair Display',serif; font-size:2.8rem; font-weight:900; color:#d4af37; margin-bottom:0; line-height:1.1; }
    .hero-sub { font-size:1.05rem; color:#8a9a7a; font-weight:300; margin-top:0.3rem; letter-spacing:0.15em; text-transform:uppercase; }
    .gold-div { height:2px; background:linear-gradient(90deg,transparent,#d4af37,transparent); margin:1.2rem 0 1.5rem 0; }
    .card { background:linear-gradient(135deg,#0f2a10,#162e14); border:1px solid #1a3a1a; border-radius:12px; padding:1.2rem 1.4rem; margin-bottom:0.8rem; }
    .card:hover { border-color:#d4af37; }
    .pname { font-family:'Playfair Display',serif; font-size:1.25rem; font-weight:700; color:#f5f0e8; }
    .prank { font-size:0.82rem; color:#d4af37; font-weight:600; text-transform:uppercase; letter-spacing:0.1em; }
    .pnarr { font-size:0.88rem; color:#8a9a7a; margin-top:0.5rem; line-height:1.5; font-style:italic; }
    .pstat { font-size:0.92rem; color:#e8e0d0; margin-top:0.4rem; line-height:1.7; }
    .pdet { font-size:0.86rem; color:#8a9a7a; margin-top:0.35rem; line-height:1.6; }
    .pill { display:inline-block; background:rgba(0,103,71,0.25); border:1px solid rgba(0,103,71,0.4); color:#e8e0d0; font-size:0.84rem; padding:0.15rem 0.5rem; border-radius:20px; margin-right:0.35rem; margin-bottom:0.3rem; }
    .bsv { display:inline-block; background:linear-gradient(135deg,#d4af37,#c4973a); color:#1a1000; font-size:0.7rem; font-weight:700; padding:0.2rem 0.55rem; border-radius:4px; letter-spacing:0.08em; text-transform:uppercase; margin-left:0.5rem; }
    .edge-pos { color:#4ade80; font-weight:600; }
    .inj-badge { display:inline-block; background:rgba(239,68,68,0.15); border:1px solid rgba(239,68,68,0.4); color:#ef4444; font-size:0.7rem; font-weight:600; padding:0.15rem 0.5rem; border-radius:4px; margin-left:0.5rem; }
    .cere-badge { display:inline-block; background:rgba(148,163,184,0.15); border:1px solid rgba(148,163,184,0.3); color:#94a3b8; font-size:0.7rem; font-weight:600; padding:0.15rem 0.5rem; border-radius:4px; margin-left:0.5rem; }
    .inj-note { background:rgba(239,68,68,0.08); border:1px solid rgba(239,68,68,0.25); border-radius:8px; padding:0.5rem 0.8rem; margin-top:0.4rem; font-size:0.85rem; color:#fca5a5; }
    .cere-note { background:rgba(148,163,184,0.08); border:1px solid rgba(148,163,184,0.2); border-radius:8px; padding:0.5rem 0.8rem; margin-top:0.4rem; font-size:0.85rem; color:#94a3b8; }
    .wp-bar-bg { display:inline-block; background:#1a3a1a; border-radius:4px; height:8px; width:100px; vertical-align:middle; overflow:hidden; }
    .wp-bar-fill { display:block; height:100%; border-radius:4px; }
    .sg-grid { display:flex; gap:1.2rem; flex-wrap:wrap; margin-top:0.3rem; }
    .sg-item { font-size:0.85rem; color:#8a9a7a; }
    .sg-val { color:#e8e0d0; font-weight:600; }
    .faq-text { font-size:1rem; color:#e8e0d0; line-height:1.7; }
    .faq-heading { font-family:'Playfair Display',serif; font-size:1.25rem; color:#d4af37; margin-top:1.5rem; margin-bottom:0.5rem; }
    .stTabs [data-baseweb="tab"] { font-family:'Source Sans 3',sans-serif !important; font-weight:600; }
    #MainMenu {visibility:hidden;} footer {visibility:hidden;} .stDeployButton {display:none;}
</style>
""", unsafe_allow_html=True)

# ─── Data ─────────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    for base in ["output","data","."]:
        p = Path(base)/"masters_2026_simulation.csv"
        if p.exists():
            return (pd.read_csv(p),
                    pd.read_csv(Path(base)/"masters_2026_predictions.csv"),
                    pd.read_csv(Path(base)/"masters_2026_betting_sheet.csv"))
    return None, None, None

sim_df, pred_df, bet_df = load_data()
if sim_df is None:
    st.error("Data files not found. Place output CSVs in an `output/` folder."); st.stop()

pc = [c for c in ["dg_id","sg_total_adj","sg_ott_adj","sg_app_adj","sg_arg_adj","sg_putt_adj","n_rounds","winner_profile_score","n_masters_rounds","recent_form_adj"] if c in pred_df.columns]
bc = [c for c in ["dg_id","best_odds_american","ev_pct","edge","is_plus_ev","kelly_stake","market_implied_prob"] if c in bet_df.columns]
m = sim_df.merge(pred_df[pc], on="dg_id", how="left").merge(bet_df[bc], on="dg_id", how="left")

# ─── Helpers ──────────────────────────────────────────────────────────────────
def fn(n):
    return f"{n.split(', ')[1]} {n.split(', ')[0]}" if ", " in str(n) else str(n)

def fo(v):
    return f"+{int(v)}" if pd.notna(v) and int(v) > 0 else (str(int(v)) if pd.notna(v) else "")

def bdg(row):
    b = ""
    if row.get("is_plus_ev",False)==True: b+='<span class="bsv">Ball Street Value</span>'
    if row["player_name"] in INJURY_WATCH: b+='<span class="inj-badge">Injury Watch</span>'
    if row["player_name"] in CEREMONIAL: b+='<span class="cere-badge">Past Champion Invite</span>'
    return b

def tier(r):
    if r==1: return "THE FAVORITE"
    if r<=3: return "TOP CONTENDER"
    if r<=8: return "CONTENDER"
    if r<=15: return "THREAT"
    if r<=25: return "DARK HORSE"
    return "LONG SHOT"

def nar(row):
    app=row.get("sg_app_adj",0) or 0; ott=row.get("sg_ott_adj",0) or 0
    nm=row.get("n_masters_rounds",0) or 0; wp=row.get("winner_profile_score",0) or 0
    form=row.get("recent_form_adj",0) or 0; parts=[]
    s=[]
    if app>0.5: s.append("elite iron play")
    elif app>0.3: s.append("strong approach game")
    if ott>0.5: s.append("big off the tee")
    elif ott>0.3: s.append("solid driving")
    if s: parts.append(f"Known for {' and '.join(s)}.")
    if nm>=16: parts.append(f"Augusta veteran with {nm}+ rounds of Masters experience.")
    elif nm>=8: parts.append(f"Knows Augusta well with {nm} rounds of experience.")
    elif 0<nm<4: parts.append("Still learning Augusta National.")
    if wp>=0.9: parts.append("Checks every box in the historical Masters winner profile.")
    elif wp>=0.7: parts.append("Matches most traits past Masters winners share.")
    elif 0<wp<0.4: parts.append("Doesn't fit the typical Masters winner profile.")
    if form>0.05: parts.append("Coming in on a hot streak.")
    elif form<-0.05: parts.append("Recent form below his baseline.")
    return " ".join(parts)

# ─── Header ───────────────────────────────────────────────────────────────────
st.markdown('<div class="hero-title">Masters 2026</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-sub">Ball Street Predictions &nbsp;&middot;&nbsp; Augusta National &nbsp;&middot;&nbsp; April 9 &ndash; 12</div>', unsafe_allow_html=True)
st.markdown('<div class="gold-div"></div>', unsafe_allow_html=True)

tab_faq, tab_top, tab_val, tab_dog, tab_deep = st.tabs(["📖 How It Works","🏆 Top 30","💰 Value Bets","🎯 Underdogs","📊 Deep Dive"])

# ═══ FAQ ══════════════════════════════════════════════════════════════════════
with tab_faq:
    st.markdown("""<div class="faq-text">
<div class="faq-heading">The Model</div>
Our predictions are built from <strong>149,000+ PGA Tour rounds</strong> of historical data, processed through a multi-layer analytics pipeline backtested against 7 years of Masters results.
<br><br><strong>1. Skill Estimation</strong> — Time-weighted strokes-gained averages across 4 categories: off the tee, approach, short game, and putting.
<br><strong>2. Augusta Course Fit</strong> — How each player's skill profile matches what Augusta demands. Elite approach play is the #1 factor.
<br><strong>3. Winner Profile</strong> — 11 criteria that 88–100% of past Masters winners shared, including Masters experience, recent major form, and driving distance.
<br><strong>4. Monte Carlo Simulation</strong> — 50,000 simulated tournaments converting skill estimates into probability distributions.

<div class="faq-heading">Ball Street Value</div>
The <strong style="color:#d4af37;">gold Ball Street Value badge</strong> appears when our model believes a player has a better chance than the current market odds suggest.

<div class="faq-heading">Status Flags</div>
<strong style="color:#ef4444;">Injury Watch</strong> — Known injury or fitness concern. Our model assumes full health — always check the latest status updates before acting on these players.<br><br>
<strong style="color:#94a3b8;">Past Champion Invite</strong> — Former Masters winners with a lifetime invitation. Most are no longer realistic contenders.

<div class="faq-heading">Reading the Numbers</div>
<strong>Win %</strong> — Probability of winning<br>
<strong>Top 5 / Top 10</strong> — Probability of finishing in that range<br>
<strong>SG</strong> — Strokes Gained vs. average PGA Tour player per round. Elite = +1.5 to +2.5<br>
<strong>Winner Profile</strong> — Match with historical Masters winner traits (0%–100%)<br>
<strong>Edge / EV</strong> — How much our model likes a player vs. the market. Positive = underpriced.

<div class="faq-heading">Disclaimer</div>
<span style="font-size:0.9rem;">Golf is unpredictable — a 15% favorite means 85% chance someone else wins. Use these alongside your own judgment. Wager responsibly.</span>
</div>""", unsafe_allow_html=True)

# ═══ TOP 30 ═══════════════════════════════════════════════════════════════════
with tab_top:
    st.markdown("### Most Likely Winners")
    st.caption("Ranked by predicted win probability from 50,000 simulated tournaments.")
    for _, r in m.head(30).iterrows():
        rk=int(r["model_rank"]); name=fn(r["player_name"]); w=r["win_prob"]*100
        t5=r["top5_prob"]*100; t10=r["top10_prob"]*100; cut=r["make_cut_prob"]*100
        sg=r.get("sg_total_adj",0) or 0; odds=fo(r.get("best_odds_american"))
        b=bdg(r); nr=nar(r); pn=r["player_name"]
        inj_note = f'<div class="inj-note">⚠️ {INJURY_WATCH[pn]}</div>' if pn in INJURY_WATCH else ""
        odds_line = f'<div class="pdet">Best available odds: <strong style="color:#e8e0d0;">{odds}</strong></div>' if odds else ""
        sg_pill = f'<span class="pill">SG: {sg:+.2f}</span>' if sg else ""
        st.markdown(f'<div class="card"><div class="prank">#{rk} &middot; {tier(rk)}{b}</div><div class="pname">{name}</div><div class="pstat"><span class="pill">Win: {w:.1f}%</span><span class="pill">Top 5: {t5:.0f}%</span><span class="pill">Top 10: {t10:.0f}%</span><span class="pill">Make Cut: {cut:.0f}%</span>{sg_pill}</div>{inj_note}<div class="pnarr">{nr}</div>{odds_line}</div>', unsafe_allow_html=True)

# ═══ VALUE BETS ═══════════════════════════════════════════════════════════════
with tab_val:
    st.markdown("### Top Value Bets")
    st.caption("Ranked by conviction — higher = best combination of edge and confidence.")
    ev_bets = m[m["is_plus_ev"]==True].sort_values("kelly_stake",ascending=False)
    for i,(_,r) in enumerate(ev_bets.iterrows(),1):
        rk=int(r["model_rank"]); name=fn(r["player_name"]); w=r["win_prob"]*100
        mkt=(r.get("market_implied_prob",0) or 0)*100; ev=r.get("ev_pct",0) or 0
        edge=(r.get("edge",0) or 0)*100; odds=fo(r.get("best_odds_american"))
        kelly=r.get("kelly_stake",0) or 0; pn=r["player_name"]
        conv="HIGH CONVICTION" if kelly>=50 else ("MODERATE" if kelly>=20 else "SMALL EDGE")
        inj='<span class="inj-badge">Injury Watch</span>' if pn in INJURY_WATCH else ""
        inj_note = f'<div class="inj-note">⚠️ {INJURY_WATCH[pn]}</div>' if pn in INJURY_WATCH else ""
        st.markdown(f'<div class="card"><div class="prank">VALUE BET #{i} &middot; {conv}<span class="bsv">Ball Street Value</span>{inj}</div><div class="pname">{name} <span style="font-size:0.85rem;color:#8a9a7a;">#{rk} overall</span></div><div class="pstat"><span class="pill">Our Model: {w:.1f}%</span><span class="pill">Market: {mkt:.1f}%</span><span class="pill edge-pos">Edge: +{edge:.1f}%</span><span class="pill">EV: +{ev:.0f}%</span></div>{inj_note}<div class="pdet">Best available odds: <strong style="color:#e8e0d0;">{odds}</strong></div></div>', unsafe_allow_html=True)

# ═══ UNDERDOGS ════════════════════════════════════════════════════════════════
with tab_dog:
    st.markdown("### Sleepers & Underdogs")
    st.caption("Longer-shot players where our model sees hidden value, sorted by edge.")
    dogs=m[(m["is_plus_ev"]==True)&(m["model_rank"]>10)].sort_values("ev_pct",ascending=False)
    if len(dogs)==0: dogs=m[m["model_rank"].between(15,40)].head(10)
    for _,r in dogs.iterrows():
        rk=int(r["model_rank"]); ev=r.get("ev_pct",0) or 0; odds=fo(r.get("best_odds_american"))
        ev_pill=f'<span class="pill edge-pos">EV: +{ev:.0f}%</span>' if ev>0 else ""
        st.markdown(f'<div class="card"><div class="prank">#{rk} &middot; UNDERDOG{bdg(r)}</div><div class="pname">{fn(r["player_name"])}</div><div class="pstat"><span class="pill">Win: {r["win_prob"]*100:.2f}%</span><span class="pill">Odds: {odds}</span>{ev_pill}</div><div class="pnarr">{nar(r)}</div></div>', unsafe_allow_html=True)

# ═══ DEEP DIVE ════════════════════════════════════════════════════════════════
with tab_deep:
    st.markdown("### Full Field Deep Dive")
    search = st.text_input("🔍 Search for a player", placeholder="Type a name... (e.g. Scheffler, Rory, Tiger)")
    display = m[m["player_name"].str.contains(search, case=False, na=False)] if search else m
    if search and len(display)==0:
        st.info(f'No players matching "{search}"')

    for _, r in display.iterrows():
        rk=int(r["model_rank"]); name=fn(r["player_name"]); pn=r["player_name"]
        w=r["win_prob"]*100; t5=r["top5_prob"]*100; t10=r["top10_prob"]*100
        t20=r["top20_prob"]*100; cut=r["make_cut_prob"]*100
        avgf=r.get("avg_finish_pos",0) or 0
        sg=r.get("sg_total_adj",0) or 0; ott=r.get("sg_ott_adj",0) or 0
        app=r.get("sg_app_adj",0) or 0; arg=r.get("sg_arg_adj",0) or 0
        putt=r.get("sg_putt_adj",0) or 0; nrnd=int(r.get("n_rounds",0) or 0)
        nm=int(r.get("n_masters_rounds",0) or 0); wp=r.get("winner_profile_score",0) or 0
        odds=fo(r.get("best_odds_american")); ev=r.get("ev_pct",0) or 0
        b=bdg(r); nr=nar(r)

        wp_pct=int(min(wp,1.0)*100)
        wp_col="#d4af37" if wp>=0.8 else ("#4ade80" if wp>=0.5 else "#8a9a7a")

        # Status notes
        notes = ""
        if pn in INJURY_WATCH:
            notes += f'<div class="inj-note">⚠️ {INJURY_WATCH[pn]}</div>'
        if pn in CEREMONIAL:
            notes += '<div class="cere-note">🏛️ Past Champion Invite — competing by tradition, not as a realistic contender.</div>'

        # Betting line
        bet_line = ""
        if odds:
            ev_part = f' &middot; <span class="edge-pos">EV: +{ev:.0f}%</span>' if ev > 0 else ""
            bet_line = f'<div class="pdet"><strong style="color:#e8e0d0;">Betting</strong> &mdash; Best available: {odds}{ev_part}</div>'

        html = f"""<div class="card">
<div class="prank">#{rk}{b}</div>
<div class="pname">{name}</div>
{notes}
<div class="pstat">
<span class="pill">Win: {w:.2f}%</span>
<span class="pill">Top 5: {t5:.0f}%</span>
<span class="pill">Top 10: {t10:.0f}%</span>
<span class="pill">Top 20: {t20:.0f}%</span>
<span class="pill">Cut: {cut:.0f}%</span>
<span class="pill">Avg Finish: {avgf:.0f}</span>
</div>
<div class="pdet"><strong style="color:#e8e0d0;">Strokes Gained</strong> <span style="color:#6a7a6a;">({nrnd} rounds)</span></div>
<div class="sg-grid">
<div class="sg-item">Total: <span class="sg-val">{sg:+.2f}</span></div>
<div class="sg-item">Off Tee: <span class="sg-val">{ott:+.2f}</span></div>
<div class="sg-item">Approach: <span class="sg-val">{app:+.2f}</span></div>
<div class="sg-item">Around Green: <span class="sg-val">{arg:+.2f}</span></div>
<div class="sg-item">Putting: <span class="sg-val">{putt:+.2f}</span></div>
</div>
<div class="pdet"><strong style="color:#e8e0d0;">Augusta</strong> &mdash; Masters rounds: {nm} &middot; Winner profile: {wp:.0%} <div class="wp-bar-bg"><div class="wp-bar-fill" style="width:{wp_pct}%;background:{wp_col};"></div></div></div>
{bet_line}
<div class="pnarr">{nr}</div>
</div>"""
        st.markdown(html, unsafe_allow_html=True)
