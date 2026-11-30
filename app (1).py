import itertools
import time
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from spk import build_matrix, ahp, topsis, turunkan_matriks, kemampuan_awal, BIDANG

st.set_page_config(page_title="SPK Pemilihan Kursus | AHP + TOPSIS", page_icon="🎓", layout="wide",
                   initial_sidebar_state="expanded")

# =====================================================================
# DATA & KONSTANTA
# =====================================================================
BLUE, BLUE_D, SKY, INK, GRAY, LINE, GOLD, GREEN, RED = "#2563EB", "#1E40AF", "#DBEAFE", "#0F172A", "#64748B", "#E2E8F0", "#F59E0B", "#10B981", "#EF4444"
PALET = ["#2563EB", "#60A5FA", "#1E3A8A", "#93C5FD", "#0EA5E9"]
KRITERIA = ["Minat", "Kemampuan", "Biaya", "Durasi", "Prospek Karier"]
JENIS = [True, True, False, False, True]  # True = benefit, False = cost
SATUAN = {"Minat": "skala 1-5", "Kemampuan": "skala 1-5", "Biaya": "juta Rp", "Durasi": "minggu", "Prospek Karier": "skala 1-5"}
DEFAULT_J = {(0, 1): 2, (0, 2): 2, (0, 3): 3, (0, 4): 1, (1, 2): 2, (1, 3): 3,
             (1, 4): 1, (2, 3): 2, (2, 4): 1 / 2, (3, 4): 1 / 3}
SAATY = [9, 8, 7, 6, 5, 4, 3, 2, 1, 1 / 2, 1 / 3, 1 / 4, 1 / 5, 1 / 6, 1 / 7, 1 / 8, 1 / 9]
DEFAULT_KATALOG = pd.DataFrame({
    "Alternatif": ["Pemrograman Python", "Jaringan (CCNA)", "Basis Data (SQL)", "Desain UI/UX", "Data Analytics"],
    "Bidang": ["Pemrograman", "Jaringan", "Basis Data", "Desain", "Analisis Data"],
    "Kesulitan": [3, 4, 3, 2, 4], "Biaya": [2.5, 4.5, 1.5, 3.0, 4.0], "Durasi": [8, 12, 6, 10, 12],
    "Prospek Dasar": [5, 4, 4, 4, 5]})
DEFAULT_MANUAL = pd.DataFrame({
    "Alternatif": ["Pemrograman Python", "Jaringan (CCNA)", "Basis Data (SQL)", "Desain UI/UX", "Data Analytics"],
    "Minat": [4, 3, 3, 5, 4], "Kemampuan": [3, 3, 4, 2, 2], "Biaya": [2.5, 4.5, 1.5, 3.0, 4.0],
    "Durasi": [8, 12, 6, 10, 12], "Prospek Karier": [5, 4, 4, 4, 5]})
DEFAULT_MINAT = {"Pemrograman": 4, "Jaringan": 3, "Basis Data": 3, "Desain": 5, "Analisis Data": 4}
MODE_P, MODE_M = "Hitung dari profilku", "Isi nilai manual"

# =====================================================================
# GAYA (CSS)
# =====================================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
:root { --blue:#2563EB; --blue-d:#1E40AF; --sky:#DBEAFE; --ink:#0F172A; --gray:#64748B; --line:#E2E8F0;
  --shadow:0 1px 2px rgba(15,23,42,.04), 0 8px 24px rgba(15,23,42,.06); }
html, body, .stApp, [class*="css"], button, input, textarea { font-family:'Inter','Segoe UI',system-ui,sans-serif; }
.stApp { background:#F1F5F9; }
.block-container { padding-top:1.4rem; padding-bottom:4rem; max-width:1200px; }
header[data-testid="stHeader"] { background:transparent; }
h1,h2,h3,h4 { color:var(--ink); letter-spacing:-.02em; }

/* sidebar */
section[data-testid="stSidebar"] { background:#fff; border-right:1px solid var(--line); }
section[data-testid="stSidebar"] .block-container { padding-top:1.2rem; }
.brand { display:flex; align-items:center; gap:12px; margin-bottom:22px; }
.brand .logo { width:42px; height:42px; border-radius:12px; background:linear-gradient(135deg,#2563EB,#1E40AF);
  display:flex; align-items:center; justify-content:center; font-size:22px; box-shadow:0 6px 16px rgba(37,99,235,.35); }
.brand b { display:block; color:var(--ink); font-size:1rem; line-height:1.2; }
.brand span { color:var(--gray); font-size:.78rem; }
.navlabel { color:var(--gray); font-size:.78rem; font-weight:600; margin:6px 0 8px 4px; }
a.nav { display:flex; align-items:center; gap:12px; padding:10px 12px; border-radius:12px; color:var(--ink) !important;
  text-decoration:none !important; font-weight:600; font-size:.93rem; transition:background .15s, transform .15s; }
a.nav:hover { background:var(--sky); transform:translateX(2px); }
a.nav .ic { width:30px; height:30px; border-radius:9px; background:#EFF6FF; display:flex; align-items:center; justify-content:center; font-size:15px; }
.sbcard { background:#F8FAFC; border:1px solid var(--line); border-radius:14px; padding:14px; margin-top:14px; }
.sbcard .row { display:flex; justify-content:space-between; font-size:.85rem; margin:6px 0; color:var(--ink); }
.sbcard .row span:first-child { color:var(--gray); }

/* hero */
.hero { position:relative; overflow:hidden; border-radius:24px; padding:44px 48px; margin-bottom:22px; color:#fff;
  background: radial-gradient(900px 300px at 100% 0%, rgba(96,165,250,.55), transparent 60%),
              linear-gradient(135deg,#1E40AF 0%,#2563EB 55%,#3B82F6 100%); box-shadow:0 18px 40px rgba(37,99,235,.28); }
.hero .chip { display:inline-block; background:rgba(255,255,255,.16); border:1px solid rgba(255,255,255,.28);
  padding:6px 14px; border-radius:999px; font-size:.82rem; font-weight:600; margin-bottom:16px; }
.hero h1 { color:#fff; font-size:clamp(1.7rem,4vw,2.7rem); line-height:1.15; font-weight:800; margin:0 0 12px 0; max-width:20ch; }
.hero p { color:#DBEAFE; font-size:clamp(1rem,2vw,1.18rem); margin:0 0 24px 0; max-width:44ch; line-height:1.55; }
.hero .acts { display:flex; gap:12px; flex-wrap:wrap; }
a.cta { display:inline-block; padding:12px 24px; border-radius:12px; font-weight:700; font-size:.95rem; text-decoration:none !important;
  background:#fff; color:var(--blue-d) !important; transition:transform .15s, box-shadow .15s; }
a.cta:hover { transform:translateY(-2px); box-shadow:0 10px 22px rgba(15,23,42,.22); }
a.cta.ghost { background:transparent; color:#fff !important; border:1px solid rgba(255,255,255,.55); }

/* section header */
.sec { display:flex; align-items:center; gap:14px; margin:34px 0 14px 0; scroll-margin-top:70px; }
.sec .step { width:36px; height:36px; border-radius:11px; background:var(--blue); color:#fff; font-weight:800;
  display:flex; align-items:center; justify-content:center; flex:none; }
.sec h2 { margin:0; font-size:1.35rem; font-weight:800; }
.sec p { margin:2px 0 0 0; color:var(--gray); font-size:.92rem; }

/* card */
div[data-testid="stVerticalBlockBorderWrapper"] { background:#fff; border:1px solid var(--line) !important; border-radius:18px;
  box-shadow:var(--shadow); }
.ct { color:var(--ink); font-weight:700; font-size:1.02rem; margin:0 0 4px 0; }
.note { color:var(--gray); font-size:.88rem; line-height:1.55; margin:0 0 6px 0; }

/* metric cards */
.mgrid { display:grid; grid-template-columns:repeat(auto-fit,minmax(210px,1fr)); gap:16px; margin-bottom:6px; }
.mc { background:#fff; border:1px solid var(--line); border-radius:18px; padding:18px 20px; box-shadow:var(--shadow); display:flex; gap:14px; align-items:center; }
.mc .ico { width:46px; height:46px; border-radius:14px; display:flex; align-items:center; justify-content:center; font-size:22px; flex:none; background:#EFF6FF; }
.mc .ico.g { background:#ECFDF5; } .mc .ico.y { background:#FFFBEB; } .mc .ico.r { background:#FEF2F2; }
.mc .lb { color:var(--gray); font-size:.8rem; font-weight:600; }
.mc .vl { color:var(--ink); font-size:1.35rem; font-weight:800; line-height:1.25; }
.mc .sb { color:var(--gray); font-size:.78rem; }

/* kartu rekomendasi */
.best { position:relative; overflow:hidden; border-radius:22px; padding:30px 34px; color:#fff; margin:6px 0 18px 0;
  background: radial-gradient(500px 200px at 100% 0%, rgba(251,191,36,.35), transparent 60%), linear-gradient(135deg,#1E3A8A,#2563EB);
  box-shadow:0 16px 36px rgba(37,99,235,.30); }
.best .tag { display:inline-flex; align-items:center; gap:8px; background:#FBBF24; color:#1F2937; font-weight:800; font-size:.8rem;
  padding:6px 14px; border-radius:999px; margin-bottom:14px; }
.best .nm { font-size:clamp(1.6rem,3.5vw,2.3rem); font-weight:800; line-height:1.15; margin-bottom:6px; }
.best .sc { color:#DBEAFE; font-size:1rem; margin-bottom:16px; }
.best .chips { display:flex; gap:8px; flex-wrap:wrap; }
.best .chips span { background:rgba(255,255,255,.14); border:1px solid rgba(255,255,255,.25); border-radius:10px; padding:6px 12px; font-size:.85rem; }

/* tabel ranking */
.tw { overflow-x:auto; }
table.rank { width:100%; border-collapse:separate; border-spacing:0; min-width:560px; }
table.rank th { text-align:left; color:var(--gray); font-size:.78rem; font-weight:600; padding:10px 14px; border-bottom:1px solid var(--line); }
table.rank td { padding:14px; border-bottom:1px solid #F1F5F9; color:var(--ink); font-size:.93rem; vertical-align:middle; }
table.rank tr.win td { background:#EFF6FF; }
table.rank tr.win td:first-child { border-radius:12px 0 0 12px; } table.rank tr.win td:last-child { border-radius:0 12px 12px 0; }
.badge { display:inline-flex; width:32px; height:32px; border-radius:10px; align-items:center; justify-content:center; font-weight:800; font-size:.9rem; background:#F1F5F9; color:var(--gray); }
.badge.r1 { background:#FEF3C7; color:#B45309; } .badge.r2 { background:#E2E8F0; color:#475569; } .badge.r3 { background:#FFEDD5; color:#C2410C; }
.pb { display:flex; align-items:center; gap:10px; min-width:170px; }
.pb .bar { flex:1; height:8px; background:#E2E8F0; border-radius:99px; overflow:hidden; }
.pb .bar > i { display:block; height:100%; background:linear-gradient(90deg,#60A5FA,#2563EB); border-radius:99px; }
.pb b { font-variant-numeric:tabular-nums; min-width:56px; }
.mini { display:inline-block; background:#DBEAFE; color:#1E40AF; font-size:.72rem; font-weight:700; padding:2px 9px; border-radius:999px; margin-left:8px; }
.gauge { position:relative; height:12px; background:var(--line); border-radius:99px; margin:12px 0 8px 0; }
.gauge > span { display:block; height:100%; border-radius:99px; }
.gauge > i { position:absolute; top:-4px; left:50%; width:2px; height:20px; background:var(--ink); }
.pill { display:inline-block; padding:4px 12px; border-radius:999px; font-size:.8rem; font-weight:700; }
.pill.ok { background:#D1FAE5; color:#047857; } .pill.bad { background:#FEE2E2; color:#B91C1C; }
.map { margin-bottom:14px; } .map .t { display:flex; justify-content:space-between; font-weight:700; font-size:.92rem; }
.map .bar { height:6px; background:#E2E8F0; border-radius:99px; margin-top:6px; overflow:hidden; } .map .bar > i { display:block; height:100%; background:var(--blue); border-radius:99px; }

/* input, tombol */
div[data-baseweb="input"], div[data-baseweb="base-input"], div[data-baseweb="select"] > div { border-radius:12px !important; }
[data-testid="stBaseButton-primary"] { background:linear-gradient(135deg,#2563EB,#1D4ED8); border:none; border-radius:14px;
  padding:.85rem 1.8rem; font-weight:700; font-size:1.02rem; box-shadow:0 8px 20px rgba(37,99,235,.32); transition:transform .15s, box-shadow .15s, filter .15s; }
[data-testid="stBaseButton-primary"]:hover { transform:translateY(-2px); box-shadow:0 12px 26px rgba(37,99,235,.42); filter:brightness(1.05); }
[data-testid="stBaseButton-primary"]:active { transform:translateY(0); }
[data-testid="stBaseButton-secondary"] { border-radius:12px; border:1px solid var(--line); font-weight:600; transition:background .15s, transform .15s; }
[data-testid="stBaseButton-secondary"]:hover { background:var(--sky); border-color:#93C5FD; color:var(--blue-d); transform:translateY(-1px); }
@media (max-width:760px) { .hero { padding:28px 22px; border-radius:18px; } .best { padding:22px; } .block-container { padding-left:1rem; padding-right:1rem; } }
@media (prefers-reduced-motion: reduce) { * { transition:none !important; } }
</style>
""", unsafe_allow_html=True)


# =====================================================================
# FUNGSI BANTU
# =====================================================================
def idn(x, d=4):
    return f"{x:.{d}f}".replace(".", ",")


def fmt_saaty(a, b):
    def f(v):
        if v == 1:
            return "Sama penting"
        return f"{a} lebih penting ({int(v)})" if v > 1 else f"{b} lebih penting ({int(round(1 / v))})"
    return f


def reset_j():
    for (i, j), v in DEFAULT_J.items():
        st.session_state[f"p{i}{j}"] = v


def metric(icon, label, value, sub="", tone=""):
    return (f'<div class="mc"><div class="ico {tone}">{icon}</div><div><div class="lb">{label}</div>'
            f'<div class="vl">{value}</div><div class="sb">{sub}</div></div></div>')


def section(no, anchor, title, desc):
    st.markdown(f'<div class="sec" id="{anchor}"><div class="step">{no}</div><div><h2>{title}</h2><p>{desc}</p></div></div>', unsafe_allow_html=True)


def plot_layout(fig, h):
    fig.update_layout(template="plotly_white", height=h, margin=dict(l=0, r=10, t=10, b=10),
                      font=dict(family="Inter, Segoe UI, sans-serif", color=INK, size=13),
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", hoverlabel=dict(bgcolor="white", font_size=13))
    return fig


# bobot AHP dihitung di awal dari state slider supaya dipakai semua bagian
for (i, j), v in DEFAULT_J.items():
    st.session_state.setdefault(f"p{i}{j}", v)
st.session_state.setdefault("dihitung", False)
judg = {(i, j): st.session_state[f"p{i}{j}"] for (i, j) in DEFAULT_J}
A = build_matrix(len(KRITERIA), judg)
res = ahp(A)
W = dict(zip(KRITERIA, res["w"]))

# =====================================================================
# HERO + RINGKASAN
# =====================================================================
st.markdown("""
<div class="hero"><span class="chip">🎓 Untuk mahasiswa, pelajar, dan pencari kursus</span>
<h1>Sistem Pendukung Keputusan Pemilihan Kursus</h1>
<p>Rekomendasi Kursus Terbaik Menggunakan Metode AHP dan TOPSIS</p>
<div class="acts"><a class="cta" href="#profil" target="_self">Mulai isi profil</a><a class="cta ghost" href="#hasil" target="_self">Lihat hasil</a></div></div>
""", unsafe_allow_html=True)
overview = st.container()

# =====================================================================
# 1. PROFIL
# =====================================================================
section(1, "profil", "Profil kamu", "Isi data dirimu. Nilainya otomatis diubah menjadi nilai kriteria untuk tiap kursus.")
mode_now = st.session_state.get("mode", MODE_P)
if mode_now == MODE_M:
    st.info("Mode manual sedang aktif di langkah 3, jadi profil ini belum dipakai.", icon=":material/info:")
r1a, r1b = st.columns(2, gap="medium")
with r1a.container(border=True):
    st.markdown('<div class="ct">🎓 Data akademik</div><p class="note">Dipakai untuk menilai kecocokan level kursus dengan kemampuanmu.</p>', unsafe_allow_html=True)
    ipk = st.number_input(":material/school: IPK (skala 4,00)", 0.0, 4.0, 3.2, 0.01, format="%.2f", key="ipk")
    pengalaman = st.slider(":material/code: Pengalaman teknis", 1, 5, 4, key="pengalaman", help="1 = belum pernah, 5 = sudah sering membuat proyek")
with r1b.container(border=True):
    st.markdown('<div class="ct">💼 Batasan dan tujuan</div><p class="note">Kursus yang melebihi batasan ini bisa disaring otomatis.</p>', unsafe_allow_html=True)
    b1, b2 = st.columns(2)
    anggaran = b1.number_input(":material/payments: Anggaran (juta Rp)", 0.5, 100.0, 5.0, 0.5, key="anggaran")
    waktu = b2.number_input(":material/schedule: Waktu (minggu)", 1, 52, 12, 1, key="waktu")
    tujuan = st.selectbox(":material/flag: Bidang karier yang dituju", ["Belum menentukan"] + BIDANG, key="tujuan")
r2a, r2b = st.columns([3, 2], gap="medium")
with r2a.container(border=True):
    st.markdown('<div class="ct">❤️ Minat per bidang</div><p class="note">1 = kurang tertarik, 5 = sangat tertarik.</p>', unsafe_allow_html=True)
    mc = st.columns(2, gap="large")
    minat = {}
    for n, b in enumerate(BIDANG):
        minat[b] = mc[n % 2].slider(b, 1, 5, DEFAULT_MINAT[b], key=f"minat_{b}")
with r2b.container(border=True):
    st.markdown('<div class="ct">🧭 Inputmu masuk ke kriteria mana?</div><p class="note">Makin besar bobot, makin besar pengaruhnya pada peringkat.</p>', unsafe_allow_html=True)
    peta = [("IPK dan pengalaman", "Kemampuan"), ("Minat per bidang", "Minat"), ("Anggaran", "Biaya"),
            ("Waktu tersedia", "Durasi"), ("Tujuan karier", "Prospek Karier")]
    mx = max(W.values())
    st.markdown("".join(f'<div class="map"><div class="t"><span>{a}</span><span>{idn(W[k])}</span></div>'
                        f'<div class="note" style="margin:0">Kriteria {k}</div><div class="bar"><i style="width:{W[k] / mx * 100:.0f}%"></i></div></div>'
                        for a, k in sorted(peta, key=lambda r: -W[r[1]])), unsafe_allow_html=True)
profil = {"ipk": ipk, "pengalaman": pengalaman, "minat": minat, "tujuan": tujuan}

# =====================================================================
# 2. BOBOT KRITERIA (AHP)
# =====================================================================
section(2, "bobot", "Bobot kriteria", "Tentukan mana yang lebih penting bagimu. AHP mengubahnya menjadi bobot dan menguji konsistensinya.")
with st.container(border=True):
    h1c, h2c = st.columns([3, 1])
    h1c.markdown('<div class="ct">⚖️ Perbandingan berpasangan</div><p class="note">Geser ke kriteria yang lebih penting. Makin jauh geserannya, makin kuat (skala 1–9).</p>', unsafe_allow_html=True)
    h2c.button("Kembalikan ke nilai awal", on_click=reset_j, icon=":material/restart_alt:", width="stretch")
    cols = st.columns(2, gap="large")
    for k, (i, j) in enumerate(itertools.combinations(range(len(KRITERIA)), 2)):
        with cols[k % 2]:
            st.select_slider(f"{KRITERIA[i]} vs {KRITERIA[j]}", options=SAATY, format_func=fmt_saaty(KRITERIA[i], KRITERIA[j]), key=f"p{i}{j}")
cw1, cw2 = st.columns([3, 2], gap="medium")
with cw1.container(border=True):
    st.markdown('<div class="ct">🥧 Komposisi bobot kriteria</div>', unsafe_allow_html=True)
    pie = go.Figure(go.Pie(labels=KRITERIA, values=[round(float(x), 4) for x in res["w"]], hole=0.62, sort=False,
                           marker=dict(colors=PALET, line=dict(color="#fff", width=3)), textinfo="percent", textfont=dict(size=13, color="#fff"),
                           hovertemplate="%{label}<br>Bobot %{value:.4f} (%{percent})<extra></extra>"))
    pie.update_layout(legend=dict(orientation="v", y=0.5, x=1.0), annotations=[dict(text="<b>Bobot</b><br>AHP", x=0.37, y=0.5, showarrow=False, font=dict(size=15, color=INK))])
    pie.update_traces(domain=dict(x=[0, 0.74]))
    st.plotly_chart(plot_layout(pie, 320), width="stretch", config={"displayModeBar": False})
with cw2.container(border=True):
    st.markdown('<div class="ct">✅ Uji konsistensi</div>', unsafe_allow_html=True)
    ok = res["konsisten"]
    pct = min(res["CR"] / 0.2, 1) * 100
    st.markdown(f'<span class="pill {"ok" if ok else "bad"}">{"Konsisten" if ok else "Belum konsisten"}</span>'
                f'<div class="gauge"><span style="width:{pct:.1f}%;background:{GREEN if ok else RED}"></span><i></i></div>'
                f'<div class="note">CR = <b>{idn(res["CR"])}</b>. Batas maksimal 0,1 (garis hitam).</div>'
                f'<p class="note" style="margin-top:10px">{"Penilaianmu tidak saling bertentangan, jadi bobot aman dipakai." if ok else "Ada penilaian yang saling bertentangan. Ubah beberapa slider sampai CR di bawah 0,1."}</p>', unsafe_allow_html=True)
    m = st.columns(2)
    m[0].metric("λ maks", idn(res["lambda_max"])); m[1].metric("CI", idn(res["CI"]))
    m[0].metric("RI (n = 5)", idn(res["RI"], 2)); m[1].metric("CR", idn(res["CR"]))
with st.expander("Lihat matriks perbandingan berpasangan"):
    st.dataframe(pd.DataFrame(A, index=KRITERIA, columns=KRITERIA).round(3), width="stretch")

# =====================================================================
# 3. DATA KURSUS
# =====================================================================
section(3, "kursus", "Data kursus", "Pilih cara pengisian nilai, lalu cek daftar kursus yang akan dibandingkan.")
M, dikeluarkan = None, []
with st.container(border=True):
    st.radio("Cara mengisi nilai kriteria", [MODE_P, MODE_M], horizontal=True, key="mode",
             help="Profil: nilai Minat, Kemampuan, dan Prospek dihitung dari langkah 1. Manual: kamu mengisi semua nilai sendiri.")
    if st.session_state["mode"] == MODE_P:
        st.markdown('<p class="note">Isi katalog kursus yang tersedia. Kesulitan dan prospek dasar memakai skala 1–5. Tambah kursus lewat baris kosong di bawah tabel.</p>', unsafe_allow_html=True)
        kat = st.data_editor(DEFAULT_KATALOG, num_rows="dynamic", width="stretch", key="katalog", column_config={
            "Alternatif": st.column_config.TextColumn("Kursus", required=True),
            "Bidang": st.column_config.SelectboxColumn("Bidang", options=BIDANG, required=True),
            "Kesulitan": st.column_config.NumberColumn("Kesulitan (1-5)", min_value=1, max_value=5, required=True),
            "Biaya": st.column_config.NumberColumn("Biaya (juta Rp)", min_value=0.01, required=True),
            "Durasi": st.column_config.NumberColumn("Durasi (minggu)", min_value=1, required=True),
            "Prospek Dasar": st.column_config.NumberColumn("Prospek dasar (1-5)", min_value=1, max_value=5, required=True)}).dropna()
        saring = st.toggle("Sembunyikan kursus yang melebihi anggaran atau waktuku", value=True, key="saring")
        if len(kat) > 0:
            M = turunkan_matriks(kat, profil)
            if saring:
                lolos = ((M["Biaya"] <= anggaran) & (M["Durasi"] <= waktu)).values
                dikeluarkan = M.loc[~lolos, "Alternatif"].tolist()
                M = M[lolos].reset_index(drop=True)
    else:
        st.markdown('<p class="note">Isi nilai tiap kursus sendiri. Minat, kemampuan, prospek: skala 1–5 (5 terbaik). Biaya dan durasi adalah <b>cost</b>: makin kecil makin baik.</p>', unsafe_allow_html=True)
        cfg = {"Alternatif": st.column_config.TextColumn("Kursus", required=True)}
        for k in KRITERIA:
            cfg[k] = st.column_config.NumberColumn(f"{k} ({SATUAN[k]})", min_value=0.01, required=True)
        M = st.data_editor(DEFAULT_MANUAL, num_rows="dynamic", width="stretch", column_config=cfg, key="data").dropna()
if st.session_state["mode"] == MODE_P:
    with st.container(border=True):
        st.markdown('<div class="ct">🧮 Nilai kriteria hasil dari profilmu</div>', unsafe_allow_html=True)
        if M is not None and len(M) > 0:
            st.dataframe(M.set_index("Alternatif"), width="stretch")
        if dikeluarkan:
            st.markdown(f'<p class="note">Tidak diikutkan karena melebihi anggaran {idn(anggaran, 1)} juta atau waktu {waktu} minggu: <b>{", ".join(dikeluarkan)}</b>.</p>', unsafe_allow_html=True)
        st.markdown(f'<p class="note">Kemampuan = 5 dikurangi selisih tingkat kesulitan kursus dan kemampuan awalmu (saat ini {idn(kemampuan_awal(ipk, pengalaman), 2)} dari 5), dibatasi 1–5. '
                    'Prospek mendapat +1 jika bidang kursus sama dengan tujuan kariermu.</p>', unsafe_allow_html=True)

# =====================================================================
# HITUNG (logika)
# =====================================================================
hasil, pesan, t, names = None, None, None, []
if M is None or len(M) < 2:
    pesan = ("Kurang dari 2 kursus yang memenuhi anggaran dan waktumu. Naikkan anggaran atau waktu di langkah 1, atau matikan penyaringan di langkah 3."
             if dikeluarkan else "Isi minimal 2 kursus dengan data lengkap di langkah 3.")
elif not res["konsisten"]:
    pesan = "Perbaiki konsistensi bobot di langkah 2 dulu."
else:
    names = M["Alternatif"].astype(str).tolist()
    t = topsis(M[KRITERIA].astype(float).values, res["w"], JENIS)
    hasil = pd.DataFrame({"Alternatif": names, "D+": t["D+"], "D−": t["D-"], "V": t["V"], "Peringkat": t["rank"]}).sort_values("Peringkat").reset_index(drop=True)

# =====================================================================
# 4. HASIL
# =====================================================================
section(4, "hasil", "Hasil rekomendasi", "Tekan tombol untuk menghitung bobot AHP dan peringkat TOPSIS dari data di atas.")
with st.container(border=True):
    cA, cB = st.columns([2, 3], vertical_alignment="center")
    cA.button("Hitung rekomendasi" if not st.session_state["dihitung"] else "Hitung ulang", type="primary", key="btn_hitung",
              icon=":material/calculate:", width="stretch")
    cB.markdown('<p class="note" style="margin:0">Setelah dihitung, hasil ikut berubah otomatis saat kamu mengubah profil, bobot, atau data kursus.</p>', unsafe_allow_html=True)
if st.session_state.get("btn_hitung"):
    if hasil is None:
        st.warning(pesan, icon=":material/warning:")
    else:
        with st.status("Memproses perhitungan...", expanded=True) as stt:
            st.write("Menghitung bobot kriteria dengan AHP")
            time.sleep(0.45)
            st.write("Menormalisasi data dan mencari solusi ideal TOPSIS")
            time.sleep(0.45)
            st.write("Menyusun peringkat kursus")
            time.sleep(0.4)
            stt.update(label="Perhitungan selesai", state="complete", expanded=False)
        st.session_state["dihitung"] = True
        st.toast("Rekomendasi berhasil dihitung", icon=":material/check_circle:")
        st.success(f"Selesai. Kursus terbaik untukmu adalah {hasil.iloc[0]['Alternatif']}.", icon=":material/check_circle:")

if st.session_state["dihitung"]:
    if hasil is None:
        st.warning(pesan, icon=":material/warning:")
    else:
        best, second = hasil.iloc[0], hasil.iloc[1]
        gap = best["V"] - second["V"]
        rowb = M[M["Alternatif"] == best["Alternatif"]].iloc[0]
        chips = "".join(f"<span>{k}: {rowb[k]:g} {'' if SATUAN[k].startswith('skala') else SATUAN[k]}</span>" for k in KRITERIA)
        st.markdown(f'<div class="best"><div class="tag">🏆 Kursus Rekomendasi Terbaik</div><div class="nm">{best["Alternatif"]}</div>'
                    f'<div class="sc">Skor preferensi {idn(best["V"])}. Peringkat berikutnya: {second["Alternatif"]} ({idn(second["V"])}).</div>'
                    f'<div class="chips">{chips}</div></div>', unsafe_allow_html=True)
        st.markdown('<div class="mgrid">' +
                    metric("📊", "Skor tertinggi", idn(best["V"]), "Skala 0–1", "") +
                    metric("📏", "Selisih peringkat 1 dan 2", idn(gap), "Tipis, pertimbangkan faktor lain" if gap < 0.02 else "Unggul jelas", "y" if gap < 0.02 else "g") +
                    metric("📚", "Kursus dinilai", f"{len(hasil)}", f"{len(dikeluarkan)} disaring" if dikeluarkan else "Semua diikutkan", "") +
                    metric("✅", "Konsistensi AHP", idn(res["CR"]), "CR ≤ 0,1", "g") + '</div>', unsafe_allow_html=True)
        if gap < 0.02:
            st.info(f"Selisih {best['Alternatif']} dan {second['Alternatif']} hanya {idn(gap)}. Keduanya hampir sama baik, jadi pertimbangkan juga jadwal atau saran mentor.", icon=":material/info:")

        with st.container(border=True):
            st.markdown('<div class="ct">🏅 Peringkat kursus</div>', unsafe_allow_html=True)
            rows = ""
            for _, r in hasil.iterrows():
                n = int(r["Peringkat"])
                rows += (f'<tr class="{"win" if n == 1 else ""}"><td><span class="badge {"r" + str(n) if n <= 3 else ""}">{n}</span></td>'
                         f'<td><b>{r["Alternatif"]}</b>{"<span class=mini>Terbaik</span>" if n == 1 else ""}</td>'
                         f'<td><div class="pb"><div class="bar"><i style="width:{r["V"] * 100:.1f}%"></i></div><b>{idn(r["V"])}</b></div></td>'
                         f'<td>{idn(r["D+"])}</td><td>{idn(r["D−"])}</td></tr>')
            st.markdown('<div class="tw"><table class="rank"><thead><tr><th>Peringkat</th><th>Kursus</th><th>Skor preferensi (V)</th><th>Jarak ke ideal (D⁺)</th><th>Jarak ke terburuk (D⁻)</th></tr></thead>'
                        f'<tbody>{rows}</tbody></table></div>', unsafe_allow_html=True)
        with st.container(border=True):
            st.markdown('<div class="ct">📈 Grafik peringkat TOPSIS</div>', unsafe_allow_html=True)
            colors = [GOLD if i == 0 else ("#2563EB" if i < 3 else "#93C5FD") for i in range(len(hasil))]
            bar = go.Figure(go.Bar(x=hasil["V"], y=hasil["Alternatif"], orientation="h", marker=dict(color=colors, cornerradius=8),
                                   text=[idn(v) for v in hasil["V"]], textposition="outside", cliponaxis=False,
                                   hovertemplate="%{y}<br>Skor %{x:.4f}<extra></extra>"))
            bar.update_yaxes(autorange="reversed", title=None, showgrid=False, tickfont=dict(size=13))
            bar.update_xaxes(range=[0, 1.05], title="Nilai preferensi (V)", gridcolor=LINE, zeroline=False)
            st.plotly_chart(plot_layout(bar, 70 * len(hasil) + 70), width="stretch", config={"displayModeBar": False})
        with st.expander("Rincian langkah perhitungan TOPSIS"):
            st.markdown("**Nilai kriteria yang dipakai**")
            st.dataframe(M.set_index("Alternatif"), width="stretch")
            st.markdown("**1. Matriks ternormalisasi (R)**")
            st.dataframe(pd.DataFrame(t["R"], index=names, columns=KRITERIA).round(4), width="stretch")
            st.markdown("**2. Matriks ternormalisasi terbobot (Y)**")
            st.dataframe(pd.DataFrame(t["Y"], index=names, columns=KRITERIA).round(4), width="stretch")
            st.markdown("**3. Solusi ideal positif (A⁺) dan negatif (A⁻)**")
            st.dataframe(pd.DataFrame([t["A+"], t["A-"]], index=["A+", "A-"], columns=KRITERIA).round(4), width="stretch")
        st.download_button("Unduh hasil (CSV)", hasil.rename(columns={"V": "Nilai Preferensi (V)"}).to_csv(index=False).encode("utf-8"),
                           "hasil_spk_kursus.csv", "text/csv", icon=":material/download:")
else:
    st.markdown('<p class="note">Belum ada hasil. Tekan <b>Hitung rekomendasi</b> di atas.</p>', unsafe_allow_html=True)

st.markdown('<p class="note" style="margin-top:28px">Acuan: Yanti &amp; Utama, <i>Sistem Pendukung Keputusan Pemilihan Pelatihan dengan Metode AHP dan TOPSIS Berbasis Web</i>, STIKOM Surabaya. '
            'Aturan penurunan nilai dari profil adalah asumsi sederhana yang dapat disesuaikan. Sistem ini membantu, bukan menggantikan keputusanmu.</p>', unsafe_allow_html=True)

# =====================================================================
# RINGKASAN (di bawah hero) + SIDEBAR  (diisi terakhir)
# =====================================================================
n_kursus = 0 if M is None else len(M)
sementara = hasil.iloc[0]["Alternatif"] if hasil is not None else "Belum tersedia"
with overview:
    st.markdown('<div class="mgrid">' +
                metric("🧩", "Kriteria penilaian", f"{len(KRITERIA)}", "Minat, kemampuan, biaya, durasi, prospek") +
                metric("📚", "Kursus dibandingkan", f"{n_kursus}", "Sesuai anggaran dan waktumu" if st.session_state["mode"] == MODE_P else "Mode manual", "") +
                metric("✅" if res["konsisten"] else "⚠️", "Konsistensi bobot", idn(res["CR"]), "Konsisten" if res["konsisten"] else "Perlu diperbaiki", "g" if res["konsisten"] else "r") +
                metric("🏆", "Pilihan sementara", sementara, "Tekan hitung di langkah 4", "y") + '</div>', unsafe_allow_html=True)

with st.sidebar:
    st.markdown('<div class="brand"><div class="logo">🎓</div><div><b>SPK Kursus</b><span>AHP + TOPSIS</span></div></div>'
                '<div class="navlabel">Navigasi</div>'
                '<a class="nav" href="#profil" target="_self"><span class="ic">👤</span>Profil kamu</a>'
                '<a class="nav" href="#bobot" target="_self"><span class="ic">⚖️</span>Bobot kriteria</a>'
                '<a class="nav" href="#kursus" target="_self"><span class="ic">📚</span>Data kursus</a>'
                '<a class="nav" href="#hasil" target="_self"><span class="ic">🏆</span>Hasil rekomendasi</a>', unsafe_allow_html=True)
    st.markdown('<div class="sbcard"><div class="navlabel" style="margin:0 0 4px 0">Status</div>'
                f'<div class="row"><span>Bobot AHP</span><b>{"Konsisten" if res["konsisten"] else "Belum konsisten"}</b></div>'
                f'<div class="row"><span>Kursus dinilai</span><b>{n_kursus}</b></div>'
                f'<div class="row"><span>Mode nilai</span><b>{"Profil" if st.session_state["mode"] == MODE_P else "Manual"}</b></div>'
                f'<div class="row"><span>Hasil</span><b>{"Sudah dihitung" if st.session_state["dihitung"] else "Belum"}</b></div></div>', unsafe_allow_html=True)
    st.markdown('<p class="note" style="margin-top:16px">Alat bantu keputusan. Keputusan akhir tetap di tanganmu.</p>', unsafe_allow_html=True)
