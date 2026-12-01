"""Logika perhitungan SPK: AHP (bobot kriteria) + TOPSIS (perankingan alternatif)."""
import numpy as np
import pandas as pd

# Random Index (Saaty) untuk n = 1..10
RI = {1: 0.0, 2: 0.0, 3: 0.58, 4: 0.90, 5: 1.12, 6: 1.24, 7: 1.32, 8: 1.41, 9: 1.45, 10: 1.49}


def build_matrix(n, judgments):
    """judgments: {(i, j): nilai} untuk i<j, nilai skala Saaty (1/9..9)."""
    A = np.ones((n, n))
    for (i, j), v in judgments.items():
        A[i, j] = v
        A[j, i] = 1.0 / v
    return A


def ahp(A):
    """Bobot prioritas (normalisasi kolom + rata-rata baris) dan uji konsistensi."""
    n = A.shape[0]
    col_sum = A.sum(axis=0)
    norm = A / col_sum
    w = norm.mean(axis=1)
    lam = float(((A @ w) / w).mean())
    ci = (lam - n) / (n - 1) if n > 1 else 0.0
    ri = RI.get(n, 1.49)
    cr = ci / ri if ri > 0 else 0.0
    return {"col_sum": col_sum, "norm": norm, "w": w, "lambda_max": lam,
            "CI": ci, "RI": ri, "CR": cr, "konsisten": cr <= 0.10}


def topsis(X, w, benefit):
    """X: matriks keputusan (m x n), w: bobot, benefit: list bool (True=benefit, False=cost)."""
    X = np.asarray(X, dtype=float)
    w = np.asarray(w, dtype=float)
    benefit = np.asarray(benefit, dtype=bool)
    denom = np.sqrt((X ** 2).sum(axis=0))
    denom[denom == 0] = 1.0
    R = X / denom                       # 1. normalisasi
    Y = R * w                           # 2. normalisasi terbobot
    a_pos = np.where(benefit, Y.max(axis=0), Y.min(axis=0))   # 3. solusi ideal +
    a_neg = np.where(benefit, Y.min(axis=0), Y.max(axis=0))   #    solusi ideal -
    d_pos = np.sqrt(((Y - a_pos) ** 2).sum(axis=1))           # 4. jarak
    d_neg = np.sqrt(((Y - a_neg) ** 2).sum(axis=1))
    total = d_pos + d_neg
    V = np.divide(d_neg, total, out=np.zeros_like(d_neg), where=total != 0)  # 5. preferensi
    rank = (-V).argsort().argsort() + 1
    return {"R": R, "Y": Y, "A+": a_pos, "A-": a_neg, "D+": d_pos, "D-": d_neg, "V": V, "rank": rank}


def to_df(M, index, columns):
    return pd.DataFrame(M, index=index, columns=columns)


# ---------- Penurunan nilai kriteria dari profil pengguna ----------
BIDANG = ["Pemrograman", "Jaringan", "Basis Data", "Desain", "Analisis Data"]


def kemampuan_awal(ipk, pengalaman):
    """Skala 1-5: rata-rata IPK (dikonversi dari skala 4) dan pengalaman teknis."""
    return (ipk / 4.0 * 5.0 + pengalaman) / 2.0


def turunkan_matriks(katalog, profil):
    """Ubah katalog kursus + profil pengguna menjadi nilai kelima kriteria.

    katalog: kolom Alternatif, Bidang, Kesulitan, Biaya, Durasi, Prospek Dasar.
    profil : dict(ipk, pengalaman, minat={bidang: 1-5}, tujuan)
    - Minat          : minat pengguna pada bidang kursus
    - Kemampuan      : 5 - |kesulitan - kemampuan awal|, dibatasi 1-5 (makin pas levelnya, makin tinggi)
    - Biaya, Durasi  : apa adanya (cost)
    - Prospek Karier : prospek dasar, +1 (maks 5) bila bidang kursus = tujuan karier pengguna
    """
    kem = kemampuan_awal(profil["ipk"], profil["pengalaman"])
    prospek = np.where(katalog["Bidang"] == profil["tujuan"],
                       np.minimum(5, katalog["Prospek Dasar"] + 1), katalog["Prospek Dasar"])
    return pd.DataFrame({
        "Alternatif": katalog["Alternatif"].values,
        "Minat": [profil["minat"].get(b, 3) for b in katalog["Bidang"]],
        "Kemampuan": (5 - (katalog["Kesulitan"] - kem).abs()).clip(1, 5).round(2).values,
        "Biaya": katalog["Biaya"].values,
        "Durasi": katalog["Durasi"].values,
        "Prospek Karier": prospek,
    })
