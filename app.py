import itertools
import numpy as np
import pandas as pd
import streamlit as st
from spk import build_matrix, ahp, topsis

st.set_page_config(page_title="SPK Pemilihan Kursus Pelatihan", page_icon="🎓", layout="wide")

KRITERIA = ["Minat", "Kemampuan", "Biaya", "Durasi", "Prospek Karier"]
JENIS = [True, True, False, False, True]  # True = benefit, False = cost
SATUAN = {"Minat": "skala 1-5", "Kemampuan": "skala 1-5", "Biaya": "juta Rp",
          "Durasi": "minggu", "Prospek Karier": "skala 1-5"}
DEFAULT_J = {(0, 1): 2, (0, 2): 2, (0, 3): 3, (0, 4): 1, (1, 2): 2, (1, 3): 3,
             (1, 4): 1, (2, 3): 2, (2, 4): 1 / 2, (3, 4): 1 / 3}
SAATY = [9, 8, 7, 6, 5, 4, 3, 2, 1, 1 / 2, 1 / 3, 1 / 4, 1 / 5, 1 / 6, 1 / 7, 1 / 8, 1 / 9]
DEFAULT_DATA = pd.DataFrame({
    "Alternatif": ["Pemrograman Python", "Jaringan (CCNA)", "Basis Data (SQL)", "Desain UI/UX", "Data Analytics"],
    "Minat": [4, 3, 3, 5, 4], "Kemampuan": [3, 3, 4, 2, 2],
    "Biaya": [2.5, 4.5, 1.5, 3.0, 4.0], "Durasi": [8, 12, 6, 10, 12],
    "Prospek Karier": [5, 4, 4, 4, 5]})


def fmt_saaty(a, b):
    def f(v):
        if v == 1:
            return "sama penting"
        return f"{a} lebih penting ({int(v)})" if v > 1 else f"{b} lebih penting ({int(round(1 / v))})"
    return f


st.title("🎓 SPK Pemilihan Kursus Pelatihan")
st.caption("Metode AHP (pembobotan kriteria) + TOPSIS (perankingan alternatif) — "
           "mengacu pada Yanti & Utama, *SPK Pemilihan Pelatihan dengan Metode AHP dan TOPSIS Berbasis Web*, STIKOM Surabaya.")

tab1, tab2, tab3, tab4 = st.tabs(["1️⃣ Bobot Kriteria (AHP)", "2️⃣ Data Alternatif", "3️⃣ Hasil (TOPSIS)", "ℹ️ Tentang"])

# ---------------- TAB 1: AHP ----------------
with tab1:
    st.subheader("Perbandingan berpasangan antar kriteria")
    st.write("Pilih kriteria mana yang lebih penting bagi Anda dan seberapa kuat (skala Saaty 1–9).")
    judg = {}
    cols = st.columns(2)
    for k, (i, j) in enumerate(itertools.combinations(range(len(KRITERIA)), 2)):
        with cols[k % 2]:
            judg[(i, j)] = st.select_slider(
                f"{KRITERIA[i]} vs {KRITERIA[j]}", options=SAATY, value=DEFAULT_J[(i, j)],
                format_func=fmt_saaty(KRITERIA[i], KRITERIA[j]), key=f"p{i}{j}")
    A = build_matrix(len(KRITERIA), judg)
    res = ahp(A)
    st.markdown("**Matriks perbandingan berpasangan**")
    st.dataframe(pd.DataFrame(A, index=KRITERIA, columns=KRITERIA).round(3), width="stretch")
    bobot = pd.DataFrame({"Bobot": res["w"], "Jenis": ["Benefit" if b else "Cost" for b in JENIS]}, index=KRITERIA)
    c1, c2 = st.columns([1, 1])
    c1.markdown("**Bobot prioritas**")
    c1.dataframe(bobot.style.format({"Bobot": "{:.4f}"}), width="stretch")
    c2.bar_chart(bobot["Bobot"])
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("λ maks", f"{res['lambda_max']:.4f}")
    m2.metric("CI", f"{res['CI']:.4f}")
    m3.metric("RI", f"{res['RI']:.2f}")
    m4.metric("CR", f"{res['CR']:.4f}")
    if res["konsisten"]:
        st.success("CR ≤ 0,1 → penilaian konsisten, bobot dapat digunakan.")
    else:
        st.error("CR > 0,1 → penilaian TIDAK konsisten. Revisi perbandingan Anda sebelum melanjutkan.")

# ---------------- TAB 2: DATA ----------------
with tab2:
    st.subheader("Data alternatif kursus")
    st.write("Edit nilai sesuai kondisi Anda. Tambah/hapus baris untuk alternatif lain. "
             "Minat, Kemampuan, Prospek: skala 1–5 (5 terbaik). Biaya (juta Rp) dan Durasi (minggu) bersifat **cost** (makin kecil makin baik).")
    cfg = {"Alternatif": st.column_config.TextColumn("Alternatif", required=True)}
    for k in KRITERIA:
        cfg[k] = st.column_config.NumberColumn(f"{k} ({SATUAN[k]})", min_value=0.01, required=True)
    data = st.data_editor(DEFAULT_DATA, num_rows="dynamic", width="stretch", column_config=cfg, key="data")

# ---------------- TAB 3: HASIL ----------------
with tab3:
    st.subheader("Hasil perankingan")
    df = data.dropna()
    if len(df) < 2:
        st.warning("Minimal 2 alternatif dengan data lengkap.")
    elif not res["konsisten"]:
        st.error("Perbaiki konsistensi bobot AHP di tab 1 terlebih dahulu.")
    else:
        names = df["Alternatif"].astype(str).tolist()
        X = df[KRITERIA].astype(float).values
        t = topsis(X, res["w"], JENIS)
        hasil = pd.DataFrame({"Alternatif": names, "D+": t["D+"], "D−": t["D-"],
                              "Nilai Preferensi (V)": t["V"], "Peringkat": t["rank"]}).sort_values("Peringkat")
        best, second = hasil.iloc[0], hasil.iloc[1]
        st.success(f"✅ **Rekomendasi: {best['Alternatif']}** (V = {best['Nilai Preferensi (V)']:.4f}). "
                   f"Peringkat 2: {second['Alternatif']} (selisih {best['Nilai Preferensi (V)'] - second['Nilai Preferensi (V)']:.4f}).")
        st.dataframe(hasil.set_index("Peringkat").style.format({"D+": "{:.4f}", "D−": "{:.4f}", "Nilai Preferensi (V)": "{:.4f}"}),
                     width="stretch")
        st.bar_chart(hasil.set_index("Alternatif")["Nilai Preferensi (V)"])
        st.download_button("⬇️ Unduh hasil (CSV)", hasil.to_csv(index=False).encode("utf-8"), "hasil_spk_kursus.csv", "text/csv")

        with st.expander("Lihat langkah perhitungan TOPSIS"):
            st.markdown("**1. Matriks ternormalisasi (R)**")
            st.dataframe(pd.DataFrame(t["R"], index=names, columns=KRITERIA).round(4))
            st.markdown("**2. Matriks ternormalisasi terbobot (Y)**")
            st.dataframe(pd.DataFrame(t["Y"], index=names, columns=KRITERIA).round(4))
            st.markdown("**3. Solusi ideal positif (A⁺) dan negatif (A⁻)**")
            st.dataframe(pd.DataFrame([t["A+"], t["A-"]], index=["A+", "A-"], columns=KRITERIA).round(4))
            st.markdown("**4–5. Jarak dan nilai preferensi** → tabel hasil di atas.")

# ---------------- TAB 4 ----------------
with tab4:
    st.markdown("""
**Masalah:** calon peserta kesulitan memilih kursus karena banyak pilihan dan beberapa kriteria saling bertentangan (minat, kemampuan, biaya, durasi, prospek).  
**Keputusan:** kursus mana yang sebaiknya diambil.  
**Metode:** AHP menghitung bobot kriteria dari perbandingan berpasangan (+ uji konsistensi CR ≤ 0,1); TOPSIS meranking alternatif berdasarkan kedekatan dengan solusi ideal.  
Sistem ini alat **pendukung** keputusan; keputusan akhir tetap di tangan pengguna.
""")
