import streamlit as st
import streamlit.components.v1 as components

# Wajib diletakkan di paling atas sebelum elemen Streamlit lainnya
st.set_page_config(
    page_title="SPK Pemilihan Pelatihan Kursus - AHP & TOPSIS",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Menghilangkan padding bawaan Streamlit agar aplikasi HTML tampil penuh
st.markdown("""
    <style>
        .block-container {
            padding-top: 0rem;
            padding-bottom: 0rem;
            padding-left: 0rem;
            padding-right: 0rem;
            max-width: 100%;
        }
        header {visibility: hidden;}
        footer {visibility: hidden;}
        iframe {
            width: 100% !important;
            border: none !important;
        }
    </style>
""", unsafe_allow_html=True)

def main():
    html_code = r"""<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SPK Pemilihan Pelatihan Kursus - Metode AHP & TOPSIS</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        body {
            font-family: 'Inter', sans-serif;
            background-color: #f8fafc;
        }
        .step-active {
            background-color: #2563eb;
            color: white;
            border-color: #2563eb;
        }
        .step-completed {
            background-color: #10b981;
            color: white;
            border-color: #10b981;
        }
        .step-pending {
            background-color: white;
            color: #64748b;
            border-color: #cbd5e1;
        }
        @media print {
            .no-print { display: none !important; }
            .print-only { display: block !important; }
            body { background: white; }
            .shadow-sm, .shadow-md, .shadow-lg { box-shadow: none !important; border: 1px solid #e2e8f0; }
        }
    </style>
</head>
<body class="text-slate-800 antialiased">

    <!-- Navbar -->
    <nav class="bg-slate-900 text-white shadow-md sticky top-0 z-50 no-print">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div class="flex items-center justify-between h-16">
                <div class="flex items-center gap-3">
                    <div class="bg-blue-600 p-2 rounded-lg">
                        <i class="fas fa-graduation-cap text-xl"></i>
                    </div>
                    <div>
                        <span class="font-bold text-lg tracking-tight block leading-none">SPK Kursus</span>
                        <span class="text-xs text-slate-400">Metode Hybrid AHP & TOPSIS</span>
                    </div>
                </div>
                
                <!-- Role Switcher & Info -->
                <div class="flex items-center gap-3">
                    <button onclick="openModal('modal-info-jurnal')" class="text-xs bg-slate-800 hover:bg-slate-700 text-slate-300 px-3 py-2 rounded-lg border border-slate-700 transition flex items-center gap-1.5">
                        <i class="fas fa-book-open text-blue-400"></i>
                        <span class="hidden sm:inline">Referensi Model Jurnal</span>
                    </button>
                    <div class="bg-slate-800 p-1 rounded-lg border border-slate-700 flex text-xs font-medium">
                        <button id="btn-role-peserta" onclick="switchRole('peserta')" class="px-3 py-1.5 rounded-md bg-blue-600 text-white transition">
                            <i class="fas fa-user-graduate mr-1"></i> Peserta
                        </button>
                        <button id="btn-role-admin" onclick="switchRole('admin')" class="px-3 py-1.5 rounded-md text-slate-300 hover:text-white transition">
                            <i class="fas fa-user-cog mr-1"></i> Bagian Pelatihan
                        </button>
                    </div>
                </div>
            </div>
        </div>
    </nav>

    <!-- Main Container -->
    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">

        <!-- ==================== VIEW: PESERTA ==================== -->
        <div id="view-peserta" class="space-y-6">
            
            <!-- Banner Pengumuman (Sesuai fitur Berita pada DFD Jurnal) -->
            <div id="announcement-banner" class="bg-gradient-to-r from-blue-600 to-indigo-700 rounded-xl p-4 text-white shadow-sm flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4 no-print">
                <div class="flex items-start gap-3">
                    <div class="bg-white/20 p-2.5 rounded-lg mt-0.5">
                        <i class="fas fa-bullhorn text-lg"></i>
                    </div>
                    <div>
                        <span class="text-[11px] uppercase tracking-wider font-semibold bg-white/20 px-2 py-0.5 rounded">Info Bagian Pelatihan</span>
                        <h3 id="banner-title" class="font-semibold text-base mt-1">Pendaftaran Pelatihan Sertifikasi Kompetensi Batch 2026 Dibuka!</h3>
                        <p id="banner-desc" class="text-xs text-blue-100 mt-0.5">Gunakan SPK ini untuk membandingkan biaya, silabus materi, sertifikasi, dan jadwal belajar sebelum mendaftar.</p>
                    </div>
                </div>
                <button onclick="resetAllSteps()" class="text-xs bg-white text-blue-700 hover:bg-blue-50 font-semibold px-3 py-2 rounded-lg shadow-sm whitespace-nowrap transition">
                    <i class="fas fa-redo-alt mr-1"></i> Reset Simulasi
                </button>
            </div>

            <!-- Stepper Progress (Alur Sesuai Diagram Alir Jurnal) -->
            <div class="bg-white rounded-xl shadow-sm border border-slate-200 p-4 no-print">
                <div class="grid grid-cols-2 md:grid-cols-4 gap-3">
                    <button onclick="goToStep(1)" id="step-btn-1" class="step-active flex items-center gap-3 p-3 rounded-lg border text-left transition">
                        <span class="w-7 h-7 rounded-full bg-white/20 flex items-center justify-center font-bold text-sm shrink-0">1</span>
                        <div>
                            <div class="text-xs font-bold">Pilih Alternatif</div>
                            <div class="text-[11px] opacity-80">Min. 2 Program Kursus</div>
                        </div>
                    </button>
                    <button onclick="goToStep(2)" id="step-btn-2" class="step-pending flex items-center gap-3 p-3 rounded-lg border text-left transition">
                        <span class="w-7 h-7 rounded-full bg-slate-100 text-slate-600 flex items-center justify-center font-bold text-sm shrink-0">2</span>
                        <div>
                            <div class="text-xs font-bold">Pembobotan AHP</div>
                            <div class="text-[11px] opacity-80">Perbandingan Kriteria</div>
                        </div>
                    </button>
                    <button onclick="goToStep(3)" id="step-btn-3" class="step-pending flex items-center gap-3 p-3 rounded-lg border text-left transition">
                        <span class="w-7 h-7 rounded-full bg-slate-100 text-slate-600 flex items-center justify-center font-bold text-sm shrink-0">3</span>
                        <div>
                            <div class="text-xs font-bold">Evaluasi & Kesiapan</div>
                            <div class="text-[11px] opacity-80">Skor & Preferensi Kursus</div>
                        </div>
                    </button>
                    <button onclick="goToStep(4)" id="step-btn-4" class="step-pending flex items-center gap-3 p-3 rounded-lg border text-left transition">
                        <span class="w-7 h-7 rounded-full bg-slate-100 text-slate-600 flex items-center justify-center font-bold text-sm shrink-0">4</span>
                        <div>
                            <div class="text-xs font-bold">Hasil TOPSIS</div>
                            <div class="text-[11px] opacity-80">Perankingan & Matriks</div>
                        </div>
                    </button>
                </div>
            </div>

            <!-- STEP 1: PILIH ALTERNATIF KURSUS -->
            <div id="step-content-1" class="bg-white rounded-xl shadow-sm border border-slate-200 p-6">
                <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 pb-4 border-b border-slate-100">
                    <div>
                        <h2 class="text-lg font-bold text-slate-800">Langkah 1: Pilih Alternatif Program Pelatihan Kursus</h2>
                        <p class="text-sm text-slate-500">Pilih minimal 2 lembaga/program kursus yang ingin Anda bandingkan (sesuai Gambar 6 pada jurnal).</p>
                    </div>
                    <div class="flex items-center gap-2">
                        <button onclick="selectAllAlternatives(true)" class="text-xs text-blue-600 hover:underline font-medium">Pilih Semua</button>
                        <span class="text-slate-300">|</span>
                        <button onclick="selectAllAlternatives(false)" class="text-xs text-slate-500 hover:underline">Batal Pilih</button>
                    </div>
                </div>

                <div id="alternatives-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 mt-5">
                    <!-- Diisi via JavaScript -->
                </div>

                <div class="mt-6 pt-4 border-t border-slate-100 flex items-center justify-between">
                    <span id="selected-count-text" class="text-sm font-medium text-slate-600">Terpilih: 0 program kursus</span>
                    <button onclick="validateAndNextStep1()" class="bg-blue-600 hover:bg-blue-700 text-white font-semibold px-6 py-2.5 rounded-lg shadow-sm transition flex items-center gap-2">
                        <span>Lanjut ke Pembobotan AHP</span>
                        <i class="fas fa-arrow-right"></i>
                    </button>
                </div>
            </div>

            <!-- STEP 2: PEMBOBOTAN KRITERIA METODE AHP -->
            <div id="step-content-2" class="hidden space-y-6">
                <div class="bg-white rounded-xl shadow-sm border border-slate-200 p-6">
                    <div class="flex flex-col md:flex-row md:items-center justify-between gap-4 pb-4 border-b border-slate-100">
                        <div>
                            <h2 class="text-lg font-bold text-slate-800">Langkah 2: Perbandingan Berpasangan Kriteria (Metode AHP)</h2>
                            <p class="text-sm text-slate-500">Tentukan tingkat kepentingan relatif antar kriteria berdasarkan prioritas kebutuhan belajar Anda (Skala Saaty 1–9).</p>
                        </div>
                        <button onclick="openModal('modal-skala-saaty')" class="text-xs bg-amber-50 text-amber-700 border border-amber-200 hover:bg-amber-100 px-3 py-2 rounded-lg font-medium flex items-center gap-1.5 shrink-0">
                            <i class="fas fa-table"></i> Tabel Skala Penilaian (1-9)
                        </button>
                    </div>

                    <!-- Pairwise Comparison Form (Sesuai Gambar 7 pada Jurnal dengan fitur Reverse) -->
                    <div class="mt-5 space-y-3" id="ahp-pairwise-container">
                        <!-- Diisi via JS -->
                    </div>

                    <!-- AHP Live Calculation & Consistency Ratio Box -->
                    <div class="mt-6 grid grid-cols-1 lg:grid-cols-3 gap-6 bg-slate-50 p-5 rounded-xl border border-slate-200">
                        <!-- Matriks Perbandingan -->
                        <div class="lg:col-span-2 overflow-x-auto">
                            <h4 class="text-xs font-bold uppercase tracking-wider text-slate-500 mb-2">Matriks Perbandingan Berpasangan & Eigen Vector (Bobot)</h4>
                            <table class="w-full text-xs text-left border-collapse bg-white rounded-lg overflow-hidden shadow-xs border border-slate-200">
                                <thead class="bg-slate-100 text-slate-700 font-semibold">
                                    <tr>
                                        <th class="p-2.5 border-b">Kriteria</th>
                                        <th class="p-2.5 border-b text-center">C1 (Biaya)</th>
                                        <th class="p-2.5 border-b text-center">C2 (Silabus)</th>
                                        <th class="p-2.5 border-b text-center">C3 (Sertifikasi)</th>
                                        <th class="p-2.5 border-b text-center">C4 (Jadwal)</th>
                                        <th class="p-2.5 border-b text-center bg-blue-50 text-blue-800">Bobot Prioritas (W)</th>
                                    </tr>
                                </thead>
                                <tbody id="ahp-matrix-body" class="divide-y divide-slate-100">
                                    <!-- Diisi via JS -->
                                </tbody>
                            </table>
                        </div>

                        <!-- Validasi Konsistensi -->
                        <div class="bg-white p-4 rounded-lg border border-slate-200 flex flex-col justify-between">
                            <div>
                                <h4 class="text-xs font-bold uppercase tracking-wider text-slate-500 mb-3">Uji Konsistensi Logis (AHP)</h4>
                                <div class="space-y-2 text-xs">
                                    <div class="flex justify-between">
                                        <span class="text-slate-500">Eigen Value Maks ($\lambda_{\max}$):</span>
                                        <span id="ahp-lambda" class="font-mono font-semibold">4.0000</span>
                                    </div>
                                    <div class="flex justify-between">
                                        <span class="text-slate-500">Consistency Index (CI):</span>
                                        <span id="ahp-ci" class="font-mono font-semibold">0.0000</span>
                                    </div>
                                    <div class="flex justify-between">
                                        <span class="text-slate-500">Random Index (RI, n=4):</span>
                                        <span class="font-mono font-semibold">0.9000</span>
                                    </div>
                                    <div class="pt-2 border-t border-slate-100 flex justify-between items-center">
                                        <span class="font-bold text-slate-700">Consistency Ratio (CR):</span>
                                        <span id="ahp-cr" class="font-mono font-bold text-sm px-2 py-0.5 rounded bg-emerald-100 text-emerald-800">0.0000</span>
                                    </div>
                                </div>
                            </div>

                            <div id="ahp-status-box" class="mt-4 p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-800 text-xs">
                                <div class="font-bold flex items-center gap-1.5">
                                    <i class="fas fa-check-circle"></i> KONSISTEN (CR &le; 0.10)
                                </div>
                                <p class="mt-1 opacity-90">Pembobotan kriteria valid dan dapat digunakan untuk perhitungan TOPSIS.</p>
                            </div>
                        </div>
                    </div>

                    <div class="mt-6 pt-4 border-t border-slate-100 flex items-center justify-between">
                        <button onclick="goToStep(1)" class="text-slate-600 hover:text-slate-900 font-medium px-4 py-2 rounded-lg border border-slate-300 transition">
                            <i class="fas fa-arrow-left mr-1"></i> Kembali
                        </button>
                        <button id="btn-next-step2" onclick="validateAndNextStep2()" class="bg-blue-600 hover:bg-blue-700 text-white font-semibold px-6 py-2.5 rounded-lg shadow-sm transition flex items-center gap-2">
                            <span>Lanjut ke Evaluasi Alternatif</span>
                            <i class="fas fa-arrow-right"></i>
                        </button>
                    </div>
                </div>
            </div>

            <!-- STEP 3: EVALUASI DATA & PENYESUAIAN PREFERENSI PESERTA -->
            <div id="step-content-3" class="hidden bg-white rounded-xl shadow-sm border border-slate-200 p-6">
                <div class="pb-4 border-b border-slate-100">
                    <h2 class="text-lg font-bold text-slate-800">Langkah 3: Verifikasi Data Kursus & Tes Kesesuaian Jadwal/Silabus</h2>
                    <p class="text-sm text-slate-500">Sesuai alur jurnal (Gambar 8), sistem memadukan data objektif lembaga kursus (Biaya, Silabus, Sertifikasi) dengan kebutuhan waktu/kesiapan peserta untuk membentuk Matriks Keputusan ($X$).</p>
                </div>

                <!-- Mini Kuesioner Preferensi Jadwal & Silabus -->
                <div class="mt-5 grid grid-cols-1 md:grid-cols-2 gap-4 bg-blue-50/60 p-4 rounded-xl border border-blue-100">
                    <div>
                        <label class="block text-xs font-bold text-slate-700 mb-1">1. Ketersediaan Waktu Belajar Anda (Mempengaruhi Skor Jadwal)</label>
                        <select id="pref-jadwal" onchange="renderDecisionMatrixPreview()" class="w-full text-sm border-slate-300 rounded-lg p-2.5 bg-white border focus:ring-2 focus:ring-blue-500 outline-none">
                            <option value="fleksibel">Sangat Fleksibel (Bisa Weekday maupun Weekend / Rekaman)</option>
                            <option value="weekend">Hanya Akhir Pekan / Malam Hari (Butuh Jadwal Fleksibel/Weekend)</option>
                            <option value="intensif">Full-time / Bootcamp Intensif (Siap Jadwal Padat Harian)</option>
                        </select>
                    </div>
                    <div>
                        <label class="block text-xs font-bold text-slate-700 mb-1">2. Target Utama Mengikuti Pelatihan Kursus</label>
                        <select id="pref-tujuan" onchange="renderDecisionMatrixPreview()" class="w-full text-sm border-slate-300 rounded-lg p-2.5 bg-white border focus:ring-2 focus:ring-blue-500 outline-none">
                            <option value="portofolio">Penguasaan Praktik & Silabus Mendalam (Project-Based)</option>
                            <option value="sertifikat">Validasi Keahlian & Sertifikasi Resmi (BNSP / Internasional)</option>
                            <option value="hemat">Efisiensi Biaya dengan Materi Esensial</option>
                        </select>
                    </div>
                </div>

                <!-- Tabel Matriks Keputusan Awal (X) -->
                <div class="mt-6">
                    <h3 class="text-sm font-bold text-slate-800 mb-2">Matriks Keputusan Awal ($X_{ij}$) — Alternatif Terpilih</h3>
                    <div class="overflow-x-auto border border-slate-200 rounded-lg">
                        <table class="w-full text-xs text-left">
                            <thead class="bg-slate-800 text-white">
                                <tr>
                                    <th class="p-3">Kode</th>
                                    <th class="p-3">Program / Lembaga Kursus</th>
                                    <th class="p-3 text-right">C1: Biaya Kursus <span class="bg-rose-500/30 text-rose-200 px-1.5 py-0.5 rounded text-[10px]">Cost</span></th>
                                    <th class="p-3 text-center">C2: Silabus Materi <span class="bg-emerald-500/30 text-emerald-200 px-1.5 py-0.5 rounded text-[10px]">Benefit</span></th>
                                    <th class="p-3 text-center">C3: Sertifikasi <span class="bg-emerald-500/30 text-emerald-200 px-1.5 py-0.5 rounded text-[10px]">Benefit</span></th>
                                    <th class="p-3 text-center">C4: Jadwal Belajar <span class="bg-emerald-500/30 text-emerald-200 px-1.5 py-0.5 rounded text-[10px]">Benefit</span></th>
                                </tr>
                            </thead>
                            <tbody id="decision-matrix-preview-body" class="divide-y divide-slate-200 bg-white">
                                <!-- Diisi via JS -->
                            </tbody>
                        </table>
                    </div>
                    <p class="text-[11px] text-slate-500 mt-2">
                        * Keterangan skala penilaian kuantitatif (1–5): <strong>Silabus</strong> (1=Dasar s/d 5=Komprehensif + Studi Kasus Industri), <strong>Sertifikasi</strong> (1=Sertifikat Kehadiran s/d 5=Sertifikasi Resmi BNSP/Global), <strong>Jadwal</strong> (1=Kaku s/d 5=Sangat Fleksibel & Menyesuaikan Preferensi Anda).
                    </p>
                </div>

                <div class="mt-6 pt-4 border-t border-slate-100 flex items-center justify-between">
                    <button onclick="goToStep(2)" class="text-slate-600 hover:text-slate-900 font-medium px-4 py-2 rounded-lg border border-slate-300 transition">
                        <i class="fas fa-arrow-left mr-1"></i> Kembali
                    </button>
                    <button onclick="calculateAndShowTOPSIS()" class="bg-emerald-600 hover:bg-emerald-700 text-white font-semibold px-6 py-2.5 rounded-lg shadow-sm transition flex items-center gap-2">
                        <i class="fas fa-calculator"></i>
                        <span>Proses Perhitungan TOPSIS & Lihat Ranking</span>
                    </button>
                </div>
            </div>

            <!-- STEP 4: HASIL PERHITUNGAN TOPSIS & PERANKINGAN -->
            <div id="step-content-4" class="hidden space-y-6">
                
                <!-- Kartu Rekomendasi Terbaik -->
                <div class="bg-white rounded-xl shadow-sm border border-slate-200 p-6">
                    <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-4 border-b border-slate-100">
                        <div>
                            <span class="text-xs font-bold uppercase tracking-wider text-emerald-600 bg-emerald-50 px-2.5 py-1 rounded-full">Hasil Akhir Rekomendasi SPK</span>
                            <h2 class="text-xl font-bold text-slate-800 mt-2">Urutan Prioritas Pelatihan Kursus Terbaik</h2>
                        </div>
                        <button onclick="window.print()" class="no-print bg-slate-800 hover:bg-slate-900 text-white text-xs font-semibold px-4 py-2.5 rounded-lg flex items-center gap-2 transition self-start">
                            <i class="fas fa-print"></i> Cetak Laporan Keputusan
                        </button>
                    </div>

                    <div class="grid grid-cols-1 lg:grid-cols-3 gap-6 mt-6">
                        <!-- Highlight Juara 1 -->
                        <div id="top-recommendation-card" class="lg:col-span-1 bg-gradient-to-br from-emerald-600 to-teal-700 text-white rounded-xl p-6 shadow-md flex flex-col justify-between">
                            <!-- Diisi via JS -->
                        </div>

                        <!-- Grafik Preferensi Vi -->
                        <div class="lg:col-span-2 bg-slate-50 rounded-xl p-4 border border-slate-200">
                            <h3 class="text-xs font-bold uppercase tracking-wider text-slate-500 mb-3">Visualisasi Nilai Preferensi Akhir ($V_i$) — Metode TOPSIS</h3>
                            <div class="h-60">
                                <canvas id="topsisChart"></canvas>
                            </div>
                        </div>
                    </div>

                    <!-- Tabel Ranking Akhir -->
                    <div class="mt-6">
                        <h3 class="text-sm font-bold text-slate-800 mb-3">Tabel Perankingan Alternatif Kursus</h3>
                        <div class="overflow-x-auto border border-slate-200 rounded-lg">
                            <table class="w-full text-xs text-left">
                                <thead class="bg-slate-800 text-white">
                                    <tr>
                                        <th class="p-3 text-center w-16">Peringkat</th>
                                        <th class="p-3">Program Kursus</th>
                                        <th class="p-3">Lembaga</th>
                                        <th class="p-3 text-right">Biaya</th>
                                        <th class="p-3 text-center">Jarak Ideal Positif ($D_i^+$)</th>
                                        <th class="p-3 text-center">Jarak Ideal Negatif ($D_i^-$)</th>
                                        <th class="p-3 text-center bg-blue-900">Nilai Preferensi ($V_i$)</th>
                                    </tr>
                                </thead>
                                <tbody id="topsis-ranking-body" class="divide-y divide-slate-200 bg-white">
                                    <!-- Diisi via JS -->
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>

                <!-- Accordion Detail Langkah Matematis TOPSIS (Transparansi Akademik) -->
                <div class="bg-white rounded-xl shadow-sm border border-slate-200 p-6">
                    <div class="flex items-center justify-between cursor-pointer" onclick="toggleMathDetails()">
                        <div>
                            <h3 class="text-base font-bold text-slate-800 flex items-center gap-2">
                                <i class="fas fa-square-root-alt text-blue-600"></i>
                                Rincian Matriks Perhitungan TOPSIS (Langkah a – e Sesuai Jurnal)
                            </h3>
                            <p class="text-xs text-slate-500">Klik untuk melihat Matriks Ternormalisasi ($R$), Matriks Terbobot ($Y$), dan Solusi Ideal ($A^+ / A^-$).</p>
                        </div>
                        <button class="text-slate-500 hover:text-slate-800 p-2">
                            <i id="math-chevron" class="fas fa-chevron-down transition-transform"></i>
                        </button>
                    </div>

                    <div id="topsis-math-details" class="hidden mt-5 pt-5 border-t border-slate-100 space-y-6">
                        <!-- 1. Matriks Ternormalisasi R -->
                        <div>
                            <h4 class="text-xs font-bold uppercase text-slate-600 mb-2">1. Matriks Keputusan Ternormalisasi ($R_{ij} = x_{ij} / \sqrt{\sum x_{ij}^2}$)</h4>
                            <div class="overflow-x-auto border border-slate-200 rounded-lg">
                                <table class="w-full text-xs text-center" id="table-norm-r"></table>
                            </div>
                        </div>

                        <!-- 2. Matriks Ternormalisasi Terbobot Y -->
                        <div>
                            <h4 class="text-xs font-bold uppercase text-slate-600 mb-2">2. Matriks Ternormalisasi Terbobot ($Y_{ij} = W_j 	imes R_{ij}$)</h4>
                            <div class="overflow-x-auto border border-slate-200 rounded-lg">
                                <table class="w-full text-xs text-center" id="table-weighted-y"></table>
                            </div>
                        </div>

                        <!-- 3. Solusi Ideal Positif & Negatif -->
                        <div>
                            <h4 class="text-xs font-bold uppercase text-slate-600 mb-2">3. Matriks Solusi Ideal Positif ($A^+$) dan Solusi Ideal Negatif ($A^-$)</h4>
                            <div class="overflow-x-auto border border-slate-200 rounded-lg">
                                <table class="w-full text-xs text-center" id="table-ideal-solutions"></table>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="flex justify-between no-print">
                    <button onclick="goToStep(3)" class="text-slate-600 hover:text-slate-900 font-medium px-4 py-2 rounded-lg border border-slate-300 bg-white transition">
                        <i class="fas fa-arrow-left mr-1"></i> Ubah Preferensi
                    </button>
                    <button onclick="goToStep(1)" class="bg-blue-600 hover:bg-blue-700 text-white font-semibold px-5 py-2 rounded-lg shadow-sm transition">
                        Mulai Perbandingan Baru
                    </button>
                </div>
            </div>
        </div>

        <!-- ==================== VIEW: BAGIAN PELATIHAN (ADMIN) ==================== -->
        <div id="view-admin" class="hidden space-y-6">
            <div class="bg-white rounded-xl shadow-sm border border-slate-200 p-6">
                <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-4 border-b border-slate-100">
                    <div>
                        <h2 class="text-lg font-bold text-slate-800">Panel Bagian Pelatihan (Manajemen Data Alternatif & Kriteria)</h2>
                        <p class="text-sm text-slate-500">Sesuai DFD Level 0 pada jurnal: Bagian Pelatihan mengelola master data alternatif kursus, biaya, silabus, sertifikasi, dan jadwal.</p>
                    </div>
                    <button onclick="openAddCourseModal()" class="bg-blue-600 hover:bg-blue-700 text-white text-xs font-semibold px-4 py-2.5 rounded-lg shadow-sm flex items-center gap-2 self-start">
                        <i class="fas fa-plus"></i> Tambah Program Kursus
                    </button>
                </div>

                <!-- Tabel Master Kursus -->
                <div class="mt-5 overflow-x-auto border border-slate-200 rounded-lg">
                    <table class="w-full text-xs text-left">
                        <thead class="bg-slate-800 text-white">
                            <tr>
                                <th class="p-3">Kode</th>
                                <th class="p-3">Nama Program & Lembaga</th>
                                <th class="p-3">Kategori</th>
                                <th class="p-3 text-right">Biaya (C1)</th>
                                <th class="p-3 text-center">Skor Silabus (C2)</th>
                                <th class="p-3 text-center">Skor Sertifikasi (C3)</th>
                                <th class="p-3 text-center">Skor Jadwal (C4)</th>
                                <th class="p-3 text-center">Aksi</th>
                            </tr>
                        </thead>
                        <tbody id="admin-courses-body" class="divide-y divide-slate-200 bg-white">
                            <!-- Diisi via JS -->
                        </tbody>
                    </table>
                </div>

                <!-- Pengaturan Pengumuman / Berita -->
                <div class="mt-8 pt-6 border-t border-slate-200">
                    <h3 class="text-sm font-bold text-slate-800 mb-3">Update Informasi / Berita Pelatihan</h3>
                    <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
                        <div>
                            <label class="block text-xs font-semibold text-slate-600 mb-1">Judul Pengumuman</label>
                            <input type="text" id="admin-news-title" class="w-full text-xs border border-slate-300 rounded-lg p-2.5" value="Pendaftaran Pelatihan Sertifikasi Kompetensi Batch 2026 Dibuka!">
                        </div>
                        <div class="md:col-span-2 flex gap-2 items-end">
                            <div class="flex-1">
                                <label class="block text-xs font-semibold text-slate-600 mb-1">Isi Pengumuman</label>
                                <input type="text" id="admin-news-desc" class="w-full text-xs border border-slate-300 rounded-lg p-2.5" value="Gunakan SPK ini untuk membandingkan biaya, silabus materi, sertifikasi, dan jadwal belajar sebelum mendaftar.">
                            </div>
                            <button onclick="updateAnnouncement()" class="bg-emerald-600 hover:bg-emerald-700 text-white text-xs font-semibold px-4 py-2.5 rounded-lg">
                                Simpan Berita
                            </button>
                        </div>
                    </div>
                </div>
            </div>
        </div>

    </main>

    <!-- MODAL: TAMBAH / EDIT KURSUS -->
    <div id="modal-course" class="fixed inset-0 bg-slate-900/50 hidden items-center justify-center z-50 p-4">
        <div class="bg-white rounded-xl max-w-lg w-full p-6 shadow-xl">
            <div class="flex justify-between items-center pb-3 border-b border-slate-100">
                <h3 id="modal-course-title" class="font-bold text-base text-slate-800">Tambah Program Pelatihan Kursus</h3>
                <button onclick="closeModal('modal-course')" class="text-slate-400 hover:text-slate-600"><i class="fas fa-times"></i></button>
            </div>
            <form id="form-course" onsubmit="saveCourse(event)" class="mt-4 space-y-3 text-xs">
                <input type="hidden" id="course-id">
                <div class="grid grid-cols-2 gap-3">
                    <div>
                        <label class="block font-semibold text-slate-700 mb-1">Nama Program Kursus</label>
                        <input type="text" id="course-name" required placeholder="Contoh: Fullstack Web Dev" class="w-full border border-slate-300 rounded-lg p-2">
                    </div>
                    <div>
                        <label class="block font-semibold text-slate-700 mb-1">Nama Lembaga</label>
                        <input type="text" id="course-provider" required placeholder="Contoh: Dicoding / Hacktiv8" class="w-full border border-slate-300 rounded-lg p-2">
                    </div>
                </div>
                <div class="grid grid-cols-2 gap-3">
                    <div>
                        <label class="block font-semibold text-slate-700 mb-1">Bidang / Kategori</label>
                        <select id="course-category" class="w-full border border-slate-300 rounded-lg p-2">
                            <option value="Pemrograman">Pemrograman</option>
                            <option value="Data & AI">Data & AI</option>
                            <option value="Jaringan & Cloud">Jaringan & Cloud</option>
                            <option value="UI/UX Design">UI/UX Design</option>
                            <option value="Basis Data">Basis Data</option>
                        </select>
                    </div>
                    <div>
                        <label class="block font-semibold text-slate-700 mb-1">Biaya Kursus (Rp) - [C1: Cost]</label>
                        <input type="number" id="course-cost" required min="50000" step="50000" placeholder="1500000" class="w-full border border-slate-300 rounded-lg p-2">
                    </div>
                </div>
                <div class="grid grid-cols-3 gap-3">
                    <div>
                        <label class="block font-semibold text-slate-700 mb-1">Silabus (1-5) [C2]</label>
                        <select id="course-syllabus" class="w-full border border-slate-300 rounded-lg p-2">
                            <option value="5">5 - Sangat Lengkap + Capstone</option>
                            <option value="4">4 - Lengkap & Praktik</option>
                            <option value="3">3 - Menengah</option>
                            <option value="2">2 - Dasar</option>
                            <option value="1">1 - Pengenalan Singkat</option>
                        </select>
                    </div>
                    <div>
                        <label class="block font-semibold text-slate-700 mb-1">Sertifikasi (1-5) [C3]</label>
                        <select id="course-cert" class="w-full border border-slate-300 rounded-lg p-2">
                            <option value="5">5 - BNSP / Global Resmi</option>
                            <option value="4">4 - Sertifikat Kompetensi Industri</option>
                            <option value="3">3 - Sertifikat Kelulusan Ujian</option>
                            <option value="2">2 - Sertifikat Lembaga Standar</option>
                            <option value="1">1 - Hanya Kehadiran</option>
                        </select>
                    </div>
                    <div>
                        <label class="block font-semibold text-slate-700 mb-1">Jadwal (1-5) [C4]</label>
                        <select id="course-schedule" class="w-full border border-slate-300 rounded-lg p-2">
                            <option value="5">5 - Sangat Fleksibel (Hybrid/Rekaman)</option>
                            <option value="4">4 - Fleksibel (Malam / Weekend)</option>
                            <option value="3">3 - Terjadwal Semi-Fleksibel</option>
                            <option value="2">2 - Terikat Hari Kerja</option>
                            <option value="1">1 - Kaku / Full-time Ketat</option>
                        </select>
                    </div>
                </div>
                <div>
                    <label class="block font-semibold text-slate-700 mb-1">Ringkasan Silabus & Detail Jadwal</label>
                    <textarea id="course-desc" rows="2" required placeholder="Jelaskan materi utama, jenis sertifikat, dan hari belajar..." class="w-full border border-slate-300 rounded-lg p-2"></textarea>
                </div>
                <div class="pt-3 flex justify-end gap-2">
                    <button type="button" onclick="closeModal('modal-course')" class="px-4 py-2 border border-slate-300 rounded-lg text-slate-600">Batal</button>
                    <button type="submit" class="px-4 py-2 bg-blue-600 text-white font-semibold rounded-lg">Simpan Program</button>
                </div>
            </form>
        </div>
    </div>

    <!-- MODAL: TABEL SKALA SAATY -->
    <div id="modal-skala-saaty" class="fixed inset-0 bg-slate-900/50 hidden items-center justify-center z-50 p-4">
        <div class="bg-white rounded-xl max-w-xl w-full p-6 shadow-xl">
            <div class="flex justify-between items-center pb-3 border-b border-slate-100">
                <h3 class="font-bold text-base text-slate-800">Tabel Skala Penilaian Perbandingan Pasangan (Saaty)</h3>
                <button onclick="closeModal('modal-skala-saaty')" class="text-slate-400 hover:text-slate-600"><i class="fas fa-times"></i></button>
            </div>
            <div class="mt-4 overflow-x-auto">
                <table class="w-full text-xs text-left border border-slate-200">
                    <thead class="bg-slate-100 font-bold">
                        <tr>
                            <th class="p-2 border-b text-center w-16">Nilai</th>
                            <th class="p-2 border-b">Definisi Kualitatif</th>
                            <th class="p-2 border-b">Keterangan</th>
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-100">
                        <tr><td class="p-2 text-center font-bold">1</td><td class="p-2 font-medium">Sama pentingnya</td><td class="p-2 text-slate-500">Kedua kriteria mempunyai pengaruh yang sama besar.</td></tr>
                        <tr><td class="p-2 text-center font-bold">3</td><td class="p-2 font-medium">Sedikit lebih penting</td><td class="p-2 text-slate-500">Pengalaman/pertimbangan sedikit memihak satu kriteria.</td></tr>
                        <tr><td class="p-2 text-center font-bold">5</td><td class="p-2 font-medium">Lebih penting</td><td class="p-2 text-slate-500">Pertimbangan kuat memihak satu kriteria dibanding pasangannya.</td></tr>
                        <tr><td class="p-2 text-center font-bold">7</td><td class="p-2 font-medium">Sangat lebih penting</td><td class="p-2 text-slate-500">Satu kriteria sangat kuat disukai dan dominan.</td></tr>
                        <tr><td class="p-2 text-center font-bold">9</td><td class="p-2 font-medium">Mutlak lebih penting</td><td class="p-2 text-slate-500">Bukti yang memihak satu kriteria memiliki tingkat tertinggi.</td></tr>
                        <tr><td class="p-2 text-center font-bold">2,4,6,8</td><td class="p-2 font-medium">Nilai tengah</td><td class="p-2 text-slate-500">Nilai kompromi di antara dua pertimbangan yang berdekatan.</td></tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>

    <!-- MODAL: REFERENSI JURNAL -->
    <div id="modal-info-jurnal" class="fixed inset-0 bg-slate-900/50 hidden items-center justify-center z-50 p-4">
        <div class="bg-white rounded-xl max-w-xl w-full p-6 shadow-xl">
            <div class="flex justify-between items-center pb-3 border-b border-slate-100">
                <h3 class="font-bold text-base text-slate-800">Arsitektur Sistem Sesuai Rujukan Jurnal</h3>
                <button onclick="closeModal('modal-info-jurnal')" class="text-slate-400 hover:text-slate-600"><i class="fas fa-times"></i></button>
            </div>
            <div class="mt-4 space-y-3 text-xs text-slate-600 leading-relaxed">
                <p>Aplikasi ini dirancang mengadaptasi metode hybrid <strong>AHP (Analytical Hierarchy Process)</strong> dan <strong>TOPSIS (Technique for Order Preference by Similarity to Ideal Solution)</strong> dari jurnal <em>"Sistem Pendukung Keputusan Pemilihan Pelatihan Dengan Metode AHP dan TOPSIS Berbasis Web"</em> (Kusuma Yanti & I Gede Arya Utama, STIKOM Surabaya).</p>
                <div class="bg-slate-50 p-3 rounded-lg border border-slate-200 space-y-1.5">
                    <div><strong>1. Peran AHP:</strong> Mengolah persepsi preferensi peserta melalui matriks perbandingan berpasangan ($n 	imes n$) untuk menghasilkan bobot prioritas kriteria ($W$) serta memvalidasi konsistensi logis ($CR \le 0.10$).</div>
                    <div><strong>2. Peran TOPSIS:</strong> Mengevaluasi alternatif program kursus berdasarkan jarak terpendek ke Solusi Ideal Positif ($D_i^+$) dan jarak terjauh dari Solusi Ideal Negatif ($D_i^-$).</div>
                    <div><strong>3. Kriteria Studi Kasus Ridlo:</strong></div>
                    <ul class="list-disc pl-5 text-slate-700">
                        <li><strong>C1 - Biaya Kursus:</strong> Atribut <em>Cost</em> (semakin murah semakin baik).</li>
                        <li><strong>C2 - Silabus Materi:</strong> Atribut <em>Benefit</em> (kelengkapan kurikulum & praktik).</li>
                        <li><strong>C3 - Sertifikasi:</strong> Atribut <em>Benefit</em> (lisensi BNSP/industri).</li>
                        <li><strong>C4 - Jadwal Belajar:</strong> Atribut <em>Benefit</em> (fleksibilitas waktu belajar).</li>
                    </ul>
                </div>
            </div>
        </div>
    </div>

    <script>
        // ==================== DATA & STATE ====================
        const CRITERIA = [
            { id: 'C1', name: 'Biaya Kursus', type: 'cost', short: 'Biaya' },
            { id: 'C2', name: 'Silabus Materi', type: 'benefit', short: 'Silabus' },
            { id: 'C3', name: 'Sertifikasi', type: 'benefit', short: 'Sertifikasi' },
            { id: 'C4', name: 'Jadwal Belajar', type: 'benefit', short: 'Jadwal' }
        ];

        const DEFAULT_COURSES = [
            {
                id: 'A1',
                name: 'Fullstack Web Developer Bootcamp',
                provider: 'Hacktiv8 Indonesia',
                category: 'Pemrograman',
                cost: 4500000,
                syllabus: 5,
                cert: 4,
                schedule: 3,
                desc: 'Silabus komprehensif (HTML, JS, React, Node.js, DB) + Final Project. Sertifikat kelulusan industri. Jadwal Senin-Jumat malam.'
            },
            {
                id: 'A2',
                name: 'Data Science & Python Specialist',
                provider: 'DQLab Academy',
                category: 'Data & AI',
                cost: 1200000,
                syllabus: 4,
                cert: 4,
                schedule: 5,
                desc: 'Materi Python, SQL, Machine Learning praktis. Sertifikat kompetensi terverifikasi. Jadwal sangat fleksibel (Self-paced + Live Weekend).'
            },
            {
                id: 'A3',
                name: 'Sertifikasi Network & Cloud Engineer',
                provider: 'ID-Networkers (IDN)',
                category: 'Jaringan & Cloud',
                cost: 3200000,
                syllabus: 5,
                cert: 5,
                schedule: 3,
                desc: 'Silabus Mikrotik, Cisco CCNA & Cloud Lab. Termasuk ujian sertifikasi resmi BNSP/Vendor. Jadwal weekend intensif.'
            },
            {
                id: 'A4',
                name: 'UI/UX Product Design Mastery',
                provider: 'Binar Academy',
                category: 'UI/UX Design',
                cost: 1800000,
                syllabus: 4,
                cert: 3,
                schedule: 4,
                desc: 'Riset pengguna, Wireframing, Prototyping Figma & Usability Testing. Sertifikat kelulusan. Jadwal malam 3x seminggu.'
            },
            {
                id: 'A5',
                name: 'Fundamental Database & SQL',
                provider: 'Dicoding Indonesia',
                category: 'Basis Data',
                cost: 750000,
                syllabus: 3,
                cert: 4,
                schedule: 5,
                desc: 'Perancangan ERD, Normalisasi, Query SQL & PostgreSQL. Sertifikat kompetensi terakreditasi. Waktu belajar bebas 24/7.'
            },
            {
                id: 'A6',
                name: 'Junior Web Programmer (Skema BNSP)',
                provider: 'LSP Informatika Nusantara',
                category: 'Pemrograman',
                cost: 2100000,
                syllabus: 4,
                cert: 5,
                schedule: 4,
                desc: 'Materi sesuai SKKNI Pemrograman Web + Uji Kompetensi Lisensi Resmi BNSP. Jadwal Sabtu-Minggu.'
            }
        ];

        // Pasangan perbandingan kriteria AHP (6 pasangan untuk 4 kriteria)
        const PAIRWISE_PAIRS = [
            { i: 0, j: 1, val: 1, rev: false }, // C1 vs C2
            { i: 0, j: 2, val: 1, rev: false }, // C1 vs C3
            { i: 0, j: 3, val: 2, rev: false }, // C1 vs C4
            { i: 1, j: 2, val: 1, rev: false }, // C2 vs C3
            { i: 1, j: 3, val: 2, rev: false }, // C2 vs C4
            { i: 2, j: 3, val: 2, rev: false }  // C3 vs C4
        ];

        let courses = JSON.parse(localStorage.getItem('spk_kursus_data')) || DEFAULT_COURSES;
        let selectedCourseIds = ['A1', 'A2', 'A3', 'A6'];
        let ahpWeights = [0.25, 0.25, 0.25, 0.25];
        let ahpCR = 0;
        let chartInstance = null;

        // ==================== INITIALIZATION ====================
        function initApp() {
            renderAlternativesGrid();
            renderPairwiseForm();
            calculateAHP();
            renderAdminTable();
        }

        function formatRupiah(num) {
            return new Intl.NumberFormat('id-ID', { style: 'currency', currency: 'IDR', maximumFractionDigits: 0 }).format(num);
        }

        // ==================== ROLE & NAVIGATION ====================
        function switchRole(role) {
            const viewPeserta = document.getElementById('view-peserta');
            const viewAdmin = document.getElementById('view-admin');
            const btnPeserta = document.getElementById('btn-role-peserta');
            const btnAdmin = document.getElementById('btn-role-admin');

            if (role === 'peserta') {
                viewPeserta.classList.remove('hidden');
                viewAdmin.classList.add('hidden');
                btnPeserta.className = 'px-3 py-1.5 rounded-md bg-blue-600 text-white transition';
                btnAdmin.className = 'px-3 py-1.5 rounded-md text-slate-300 hover:text-white transition';
                renderAlternativesGrid();
            } else {
                viewPeserta.classList.add('hidden');
                viewAdmin.classList.remove('hidden');
                btnAdmin.className = 'px-3 py-1.5 rounded-md bg-blue-600 text-white transition';
                btnPeserta.className = 'px-3 py-1.5 rounded-md text-slate-300 hover:text-white transition';
                renderAdminTable();
            }
        }

        function goToStep(step) {
            if (step > 1 && selectedCourseIds.length < 2) {
                alert('Silakan pilih minimal 2 alternatif program kursus terlebih dahulu.');
                return;
            }
            if (step > 2 && ahpCR > 0.10) {
                alert('Consistency Ratio (CR) AHP masih > 0.10. Harap sesuaikan perbandingan kriteria agar konsisten.');
                return;
            }

            for (let s = 1; s <= 4; s++) {
                const content = document.getElementById(`step-content-${s}`);
                const btn = document.getElementById(`step-btn-${s}`);
                if (s === step) {
                    content.classList.remove('hidden');
                    btn.className = 'step-active flex items-center gap-3 p-3 rounded-lg border text-left transition';
                } else {
                    content.classList.add('hidden');
                    btn.className = s < step 
                        ? 'step-completed flex items-center gap-3 p-3 rounded-lg border text-left transition'
                        : 'step-pending flex items-center gap-3 p-3 rounded-lg border text-left transition';
                }
            }

            if (step === 3) renderDecisionMatrixPreview();
        }

        function resetAllSteps() {
            PAIRWISE_PAIRS.forEach(p => { p.val = 1; p.rev = false; });
            renderPairwiseForm();
            calculateAHP();
            goToStep(1);
        }

        // ==================== STEP 1: PILIH ALTERNATIF ====================
        function renderAlternativesGrid() {
            const grid = document.getElementById('alternatives-grid');
            grid.innerHTML = courses.map(c => {
                const isSelected = selectedCourseIds.includes(c.id);
                return `
                <div onclick="toggleCourseSelection('${c.id}')" class="cursor-pointer rounded-xl border-2 p-4 transition relative ${isSelected ? 'border-blue-600 bg-blue-50/40' : 'border-slate-200 hover:border-blue-300 bg-white'}">
                    <div class="flex justify-between items-start gap-2">
                        <span class="text-[11px] font-bold px-2 py-0.5 rounded bg-slate-100 text-slate-600">${c.id} • ${c.category}</span>
                        <div class="w-5 h-5 rounded flex items-center justify-center border ${isSelected ? 'bg-blue-600 border-blue-600 text-white' : 'border-slate-300 bg-white'}">
                            ${isSelected ? '<i class="fas fa-check text-xs"></i>' : ''}
                        </div>
                    </div>
                    <h3 class="font-bold text-sm text-slate-800 mt-2">${c.name}</h3>
                    <p class="text-xs text-blue-600 font-medium">${c.provider}</p>
                    <p class="text-xs text-slate-500 mt-2 line-clamp-2">${c.desc}</p>
                    <div class="mt-3 pt-3 border-t border-slate-100 grid grid-cols-2 gap-2 text-[11px]">
                        <div><span class="text-slate-400 block">Biaya:</span><strong class="text-slate-800">${formatRupiah(c.cost)}</strong></div>
                        <div><span class="text-slate-400 block">Sertifikasi:</span><strong class="text-slate-800">Skor ${c.cert}/5</strong></div>
                        <div><span class="text-slate-400 block">Silabus:</span><strong class="text-slate-800">Skor ${c.syllabus}/5</strong></div>
                        <div><span class="text-slate-400 block">Jadwal:</span><strong class="text-slate-800">Skor ${c.schedule}/5</strong></div>
                    </div>
                </div>`;
            }).join('');
            document.getElementById('selected-count-text').innerText = `Terpilih: ${selectedCourseIds.length} program kursus`;
        }

        function toggleCourseSelection(id) {
            if (selectedCourseIds.includes(id)) {
                selectedCourseIds = selectedCourseIds.filter(item => item !== id);
            } else {
                selectedCourseIds.push(id);
            }
            renderAlternativesGrid();
        }

        function selectAllAlternatives(selectAll) {
            selectedCourseIds = selectAll ? courses.map(c => c.id) : [];
            renderAlternativesGrid();
        }

        function validateAndNextStep1() {
            if (selectedCourseIds.length < 2) {
                alert('Anda harus memilih minimal 2 alternatif program kursus untuk dibandingkan.');
                return;
            }
            goToStep(2);
        }

        // ==================== STEP 2: PERHITUNGAN AHP ====================
        function renderPairwiseForm() {
            const container = document.getElementById('ahp-pairwise-container');
            const scaleLabels = {
                1: '1 - Sama pentingnya',
                2: '2 - Mendekati sedikit lebih penting',
                3: '3 - Sedikit lebih penting',
                4: '4 - Mendekati lebih penting',
                5: '5 - Lebih penting',
                6: '6 - Mendekati sangat penting',
                7: '7 - Sangat lebih penting',
                8: '8 - Mendekati mutlak penting',
                9: '9 - Mutlak lebih penting'
            };

            container.innerHTML = PAIRWISE_PAIRS.map((pair, idx) => {
                const leftCrit = pair.rev ? CRITERIA[pair.j] : CRITERIA[pair.i];
                const rightCrit = pair.rev ? CRITERIA[pair.i] : CRITERIA[pair.j];

                return `
                <div class="grid grid-cols-1 md:grid-cols-12 items-center gap-3 p-3 rounded-lg border border-slate-200 bg-slate-50/50">
                    <div class="md:col-span-3 font-semibold text-xs text-slate-800 md:text-right">
                        <span class="text-blue-600 font-bold">[${leftCrit.id}]</span> ${leftCrit.name}
                    </div>
                    <div class="md:col-span-4">
                        <select onchange="updatePairwiseVal(${idx}, this.value)" class="w-full text-xs border border-slate-300 rounded-lg p-2 bg-white font-medium text-slate-700">
                            ${Object.entries(scaleLabels).map(([val, label]) => 
                                `<option value="${val}" ${pair.val == val ? 'selected' : ''}>${label}</option>`
                            ).join('')}
                        </select>
                    </div>
                    <div class="md:col-span-3 font-semibold text-xs text-slate-800">
                        <span class="text-indigo-600 font-bold">[${rightCrit.id}]</span> ${rightCrit.name}
                    </div>
                    <div class="md:col-span-2 flex justify-end">
                        <label class="inline-flex items-center gap-1.5 text-[11px] text-slate-600 cursor-pointer bg-white px-2.5 py-1.5 rounded border border-slate-200 hover:bg-slate-100">
                            <input type="checkbox" ${pair.rev ? 'checked' : ''} onchange="toggleReversePair(${idx})" class="rounded text-blue-600">
                            <span>Reverse</span>
                        </label>
                    </div>
                </div>`;
            }).join('');
        }

        function updatePairwiseVal(idx, val) {
            PAIRWISE_PAIRS[idx].val = parseFloat(val);
            calculateAHP();
        }

        function toggleReversePair(idx) {
            PAIRWISE_PAIRS[idx].rev = !PAIRWISE_PAIRS[idx].rev;
            renderPairwiseForm();
            calculateAHP();
        }

        function calculateAHP() {
            const n = 4;
            let matrix = Array.from({ length: n }, () => Array(n).fill(1));

            PAIRWISE_PAIRS.forEach(p => {
                if (!p.rev) {
                    matrix[p.i][p.j] = p.val;
                    matrix[p.j][p.i] = 1 / p.val;
                } else {
                    matrix[p.j][p.i] = p.val;
                    matrix[p.i][p.j] = 1 / p.val;
                }
            });

            // 1. Jumlahkan setiap kolom
            let colSums = Array(n).fill(0);
            for (let j = 0; j < n; j++) {
                for (let i = 0; i < n; i++) {
                    colSums[j] += matrix[i][j];
                }
            }

            // 2. Normalisasi matriks & hitung rata-rata baris (Eigen Vector / Bobot W)
            let weights = Array(n).fill(0);
            for (let i = 0; i < n; i++) {
                let rowSum = 0;
                for (let j = 0; j < n; j++) {
                    rowSum += matrix[i][j] / colSums[j];
                }
                weights[i] = rowSum / n;
            }
            ahpWeights = weights;

            // 3. Hitung Eigen Value Maksimum (lambda_max) sesuai rumus jurnal
            let lambdaMax = 0;
            for (let i = 0; i < n; i++) {
                let aw = 0;
                for (let j = 0; j < n; j++) {
                    aw += matrix[i][j] * weights[j];
                }
                lambdaMax += aw / weights[i];
            }
            lambdaMax = lambdaMax / n;

            // 4. Hitung CI dan CR (RI untuk n=4 adalah 0.90)
            const ci = (lambdaMax - n) / (n - 1);
            const ri = 0.90;
            const cr = Math.max(0, ci / ri);
            ahpCR = cr;

            // Render Tabel Matriks AHP
            const tbody = document.getElementById('ahp-matrix-body');
            tbody.innerHTML = CRITERIA.map((crit, i) => `
                <tr>
                    <td class="p-2.5 font-semibold text-slate-700">${crit.id} (${crit.short})</td>
                    ${matrix[i].map(v => `<td class="p-2.5 text-center font-mono text-slate-600">${v.toFixed(3)}</td>`).join('')}
                    <td class="p-2.5 text-center font-mono font-bold bg-blue-50/70 text-blue-700">${(weights[i] * 100).toFixed(2)}% <span class="text-[10px] font-normal text-slate-500">(${weights[i].toFixed(4)})</span></td>
                </tr>
            `).join('');

            document.getElementById('ahp-lambda').innerText = lambdaMax.toFixed(4);
            document.getElementById('ahp-ci').innerText = ci.toFixed(4);
            document.getElementById('ahp-cr').innerText = cr.toFixed(4);

            const statusBox = document.getElementById('ahp-status-box');
            const crBadge = document.getElementById('ahp-cr');
            if (cr <= 0.10) {
                crBadge.className = 'font-mono font-bold text-sm px-2 py-0.5 rounded bg-emerald-100 text-emerald-800';
                statusBox.className = 'mt-4 p-3 rounded-lg bg-emerald-50 border border-emerald-200 text-emerald-800 text-xs';
                statusBox.innerHTML = `<div class="font-bold flex items-center gap-1.5"><i class="fas fa-check-circle"></i> KONSISTEN (CR &le; 0.10)</div><p class="mt-1 opacity-90">Pembobotan kriteria valid dan siap diproses ke tahap TOPSIS.</p>`;
            } else {
                crBadge.className = 'font-mono font-bold text-sm px-2 py-0.5 rounded bg-rose-100 text-rose-800';
                statusBox.className = 'mt-4 p-3 rounded-lg bg-rose-50 border border-rose-200 text-rose-800 text-xs';
                statusBox.innerHTML = `<div class="font-bold flex items-center gap-1.5"><i class="fas fa-exclamation-triangle"></i> TIDAK KONSISTEN (CR > 0.10)</div><p class="mt-1 opacity-90">Tingkat inkonsistensi melebihi 10%. Sesuaikan kembali nilai perbandingan di atas.</p>`;
            }
        }

        function validateAndNextStep2() {
            if (ahpCR > 0.10) {
                alert('Nilai Consistency Ratio (CR) melebihi 0.10. Sesuai aturan metode AHP pada jurnal, harap revisi penilaian perbandingan kriteria terlebih dahulu.');
                return;
            }
            goToStep(3);
        }

        // ==================== STEP 3 & 4: MATRIKS KEPUTUSAN & TOPSIS ====================
        function getAdjustedSelectedCourses() {
            const prefJadwal = document.getElementById('pref-jadwal')?.value || 'fleksibel';
            const prefTujuan = document.getElementById('pref-tujuan')?.value || 'portofolio';

            return courses
                .filter(c => selectedCourseIds.includes(c.id))
                .map(c => {
                    let adjSchedule = c.schedule;
                    let adjSyllabus = c.syllabus;
                    let adjCert = c.cert;

                    // Penyesuaian skor kesesuaian preferensi peserta
                    if (prefJadwal === 'weekend' && c.schedule >= 4) adjSchedule = Math.min(5, c.schedule + 0.5);
                    if (prefJadwal === 'intensif' && c.schedule <= 3) adjSchedule = Math.min(5, c.schedule + 1);
                    if (prefTujuan === 'sertifikat' && c.cert === 5) adjCert = 5.5;
                    if (prefTujuan === 'portofolio' && c.syllabus === 5) adjSyllabus = 5.5;

                    return {
                        ...c,
                        values: [c.cost, adjSyllabus, adjCert, adjSchedule]
                    };
                });
        }

        function renderDecisionMatrixPreview() {
            const activeCourses = getAdjustedSelectedCourses();
            const tbody = document.getElementById('decision-matrix-preview-body');
            tbody.innerHTML = activeCourses.map(c => `
                <tr>
                    <td class="p-3 font-bold text-blue-600">${c.id}</td>
                    <td class="p-3"><div class="font-semibold text-slate-800">${c.name}</div><div class="text-[11px] text-slate-500">${c.provider}</div></td>
                    <td class="p-3 text-right font-mono font-medium">${formatRupiah(c.values[0])}</td>
                    <td class="p-3 text-center font-mono">${c.values[1].toFixed(1)}</td>
                    <td class="p-3 text-center font-mono">${c.values[2].toFixed(1)}</td>
                    <td class="p-3 text-center font-mono">${c.values[3].toFixed(1)}</td>
                </tr>
            `).join('');
        }

        function calculateAndShowTOPSIS() {
            const alts = getAdjustedSelectedCourses();
            const m = alts.length;
            const n = 4;

            // Langkah a: Matriks Keputusan Ternormalisasi (R)
            let denom = Array(n).fill(0);
            for (let j = 0; j < n; j++) {
                let sumSq = 0;
                for (let i = 0; i < m; i++) {
                    sumSq += Math.pow(alts[i].values[j], 2);
                }
                denom[j] = Math.sqrt(sumSq);
            }

            let R = Array.from({ length: m }, (_, i) =>
                Array.from({ length: n }, (_, j) => alts[i].values[j] / denom[j])
            );

            // Langkah b: Matriks Ternormalisasi Terbobot (Y)
            let Y = Array.from({ length: m }, (_, i) =>
                Array.from({ length: n }, (_, j) => R[i][j] * ahpWeights[j])
            );

            // Langkah c: Solusi Ideal Positif (A+) dan Negatif (A-)
            // C1 = Cost (min untuk A+, max untuk A-), C2..C4 = Benefit (max untuk A+, min untuk A-)
            let idealPos = Array(n).fill(0);
            let idealNeg = Array(n).fill(0);

            for (let j = 0; j < n; j++) {
                const colVals = Y.map(row => row[j]);
                if (CRITERIA[j].type === 'cost') {
                    idealPos[j] = Math.min(...colVals);
                    idealNeg[j] = Math.max(...colVals);
                } else {
                    idealPos[j] = Math.max(...colVals);
                    idealNeg[j] = Math.min(...colVals);
                }
            }

            // Langkah d & e: Jarak D+, D-, dan Nilai Preferensi Vi
            let results = alts.map((alt, i) => {
                let sumPos = 0;
                let sumNeg = 0;
                for (let j = 0; j < n; j++) {
                    sumPos += Math.pow(idealPos[j] - Y[i][j], 2);
                    sumNeg += Math.pow(Y[i][j] - idealNeg[j], 2);
                }
                const dPos = Math.sqrt(sumPos);
                const dNeg = Math.sqrt(sumNeg);
                const vScore = (dNeg + dPos) === 0 ? 0 : dNeg / (dNeg + dPos);

                return {
                    ...alt,
                    rRow: R[i],
                    yRow: Y[i],
                    dPos,
                    dNeg,
                    vScore
                };
            });

            // Urutkan dari nilai Vi tertinggi
            results.sort((a, b) => b.vScore - a.vScore);

            renderTOPSISResults(results, idealPos, idealNeg);
            goToStep(4);
        }

        function renderTOPSISResults(results, idealPos, idealNeg) {
            const best = results[0];

            // 1. Kartu Rekomendasi Terbaik
            document.getElementById('top-recommendation-card').innerHTML = `
                <div>
                    <div class="flex items-center justify-between">
                        <span class="bg-white/20 text-white text-[11px] font-bold px-2.5 py-1 rounded-full">PERINGKAT #1 TERBAIK</span>
                        <i class="fas fa-award text-2xl text-amber-300"></i>
                    </div>
                    <h3 class="text-xl font-bold mt-4 leading-snug">${best.name}</h3>
                    <p class="text-emerald-100 text-xs font-medium mt-1">${best.provider} • ${best.category}</p>
                    <p class="text-xs text-white/90 mt-3 leading-relaxed">${best.desc}</p>
                </div>
                <div class="mt-6 pt-4 border-t border-white/20">
                    <div class="flex justify-between items-end">
                        <div>
                            <span class="text-[11px] text-emerald-100 block">Biaya Pelatihan</span>
                            <span class="font-bold text-base">${formatRupiah(best.cost)}</span>
                        </div>
                        <div class="text-right">
                            <span class="text-[11px] text-emerald-100 block">Nilai Preferensi ($V_i$)</span>
                            <span class="font-mono font-bold text-2xl">${best.vScore.toFixed(4)}</span>
                        </div>
                    </div>
                </div>
            `;

            // 2. Tabel Ranking
            document.getElementById('topsis-ranking-body').innerHTML = results.map((res, idx) => `
                <tr class="${idx === 0 ? 'bg-emerald-50/60 font-semibold' : ''}">
                    <td class="p-3 text-center">
                        <span class="inline-flex items-center justify-center w-6 h-6 rounded-full text-xs font-bold ${idx === 0 ? 'bg-emerald-600 text-white' : 'bg-slate-200 text-slate-700'}">
                            ${idx + 1}
                        </span>
                    </td>
                    <td class="p-3 text-slate-800">${res.name} <span class="text-slate-400 font-normal">(${res.id})</span></td>
                    <td class="p-3 text-slate-600">${res.provider}</td>
                    <td class="p-3 text-right font-mono">${formatRupiah(res.cost)}</td>
                    <td class="p-3 text-center font-mono text-slate-600">${res.dPos.toFixed(4)}</td>
                    <td class="p-3 text-center font-mono text-slate-600">${res.dNeg.toFixed(4)}</td>
                    <td class="p-3 text-center font-mono font-bold text-blue-700 bg-blue-50/50">${res.vScore.toFixed(4)}</td>
                </tr>
            `).join('');

            // 3. Render Matriks Detail (R, Y, Ideal)
            const headerCols = `
                <thead class="bg-slate-100 font-semibold text-slate-700">
                    <tr>
                        <th class="p-2 text-left">Alternatif</th>
                        <th class="p-2">C1 (Biaya)</th>
                        <th class="p-2">C2 (Silabus)</th>
                        <th class="p-2">C3 (Sertifikasi)</th>
                        <th class="p-2">C4 (Jadwal)</th>
                    </tr>
                </thead>`;

            document.getElementById('table-norm-r').innerHTML = headerCols + `<tbody class="divide-y divide-slate-100">` +
                results.map(r => `<tr><td class="p-2 text-left font-semibold">${r.id} - ${r.name}</td>${r.rRow.map(v => `<td class="p-2 font-mono">${v.toFixed(4)}</td>`).join('')}</tr>`).join('') + `</tbody>`;

            document.getElementById('table-weighted-y').innerHTML = headerCols + `<tbody class="divide-y divide-slate-100">` +
                results.map(r => `<tr><td class="p-2 text-left font-semibold">${r.id} - ${r.name}</td>${r.yRow.map(v => `<td class="p-2 font-mono">${v.toFixed(4)}</td>`).join('')}</tr>`).join('') + `</tbody>`;

            document.getElementById('table-ideal-solutions').innerHTML = `
                <thead class="bg-slate-100 font-semibold text-slate-700">
                    <tr>
                        <th class="p-2 text-left">Solusi Ideal</th>
                        <th class="p-2">C1 (Cost)</th>
                        <th class="p-2">C2 (Benefit)</th>
                        <th class="p-2">C3 (Benefit)</th>
                        <th class="p-2">C4 (Benefit)</th>
                    </tr>
                </thead>
                <tbody class="divide-y divide-slate-100">
                    <tr class="bg-emerald-50/40"><td class="p-2 text-left font-bold text-emerald-700">Solusi Ideal Positif ($A^+$)</td>${idealPos.map(v => `<td class="p-2 font-mono font-semibold">${v.toFixed(4)}</td>`).join('')}</tr>
                    <tr class="bg-rose-50/40"><td class="p-2 text-left font-bold text-rose-700">Solusi Ideal Negatif ($A^-$)</td>${idealNeg.map(v => `<td class="p-2 font-mono font-semibold">${v.toFixed(4)}</td>`).join('')}</tr>
                </tbody>`;

            // 4. Chart.js Visualisasi
            const ctx = document.getElementById('topsisChart').getContext('2d');
            if (chartInstance) chartInstance.destroy();
            chartInstance = new Chart(ctx, {
                type: 'bar',
                data: {
                    labels: results.map(r => `${r.id}: ${r.name.substring(0, 22)}...`),
                    datasets: [{
                        label: 'Nilai Preferensi TOPSIS (Vi)',
                        data: results.map(r => r.vScore.toFixed(4)),
                        backgroundColor: results.map((_, idx) => idx === 0 ? '#10b981' : '#3b82f6'),
                        borderRadius: 6
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: { legend: { display: false } },
                    scales: {
                        y: { beginAtZero: true, max: 1, title: { display: true, text: 'Skor Vi (0 - 1)' } }
                    }
                }
            });
        }

        function toggleMathDetails() {
            const box = document.getElementById('topsis-math-details');
            const icon = document.getElementById('math-chevron');
            box.classList.toggle('hidden');
            icon.classList.toggle('rotate-180');
        }

        // ==================== ADMIN / BAGIAN PELATIHAN CRUD ====================
        function renderAdminTable() {
            const tbody = document.getElementById('admin-courses-body');
            tbody.innerHTML = courses.map(c => `
                <tr>
                    <td class="p-3 font-bold text-blue-600">${c.id}</td>
                    <td class="p-3"><div class="font-semibold text-slate-800">${c.name}</div><div class="text-[11px] text-slate-500">${c.provider}</div></td>
                    <td class="p-3"><span class="px-2 py-0.5 bg-slate-100 rounded text-slate-700">${c.category}</span></td>
                    <td class="p-3 text-right font-mono">${formatRupiah(c.cost)}</td>
                    <td class="p-3 text-center font-semibold">${c.syllabus} / 5</td>
                    <td class="p-3 text-center font-semibold">${c.cert} / 5</td>
                    <td class="p-3 text-center font-semibold">${c.schedule} / 5</td>
                    <td class="p-3 text-center space-x-1">
                        <button onclick="editCourse('${c.id}')" class="text-amber-600 hover:bg-amber-50 p-1.5 rounded" title="Edit"><i class="fas fa-edit"></i></button>
                        <button onclick="deleteCourse('${c.id}')" class="text-rose-600 hover:bg-rose-50 p-1.5 rounded" title="Hapus"><i class="fas fa-trash"></i></button>
                    </td>
                </tr>
            `).join('');
        }

        function openAddCourseModal() {
            document.getElementById('modal-course-title').innerText = 'Tambah Program Pelatihan Kursus';
            document.getElementById('form-course').reset();
            document.getElementById('course-id').value = '';
            openModal('modal-course');
        }

        function editCourse(id) {
            const c = courses.find(item => item.id === id);
            if (!c) return;
            document.getElementById('modal-course-title').innerText = 'Edit Program Pelatihan Kursus';
            document.getElementById('course-id').value = c.id;
            document.getElementById('course-name').value = c.name;
            document.getElementById('course-provider').value = c.provider;
            document.getElementById('course-category').value = c.category;
            document.getElementById('course-cost').value = c.cost;
            document.getElementById('course-syllabus').value = c.syllabus;
            document.getElementById('course-cert').value = c.cert;
            document.getElementById('course-schedule').value = c.schedule;
            document.getElementById('course-desc').value = c.desc;
            openModal('modal-course');
        }

        function saveCourse(e) {
            e.preventDefault();
            const id = document.getElementById('course-id').value;
            const newObj = {
                id: id || 'A' + (courses.length + 1),
                name: document.getElementById('course-name').value,
                provider: document.getElementById('course-provider').value,
                category: document.getElementById('course-category').value,
                cost: parseFloat(document.getElementById('course-cost').value),
                syllabus: parseInt(document.getElementById('course-syllabus').value),
                cert: parseInt(document.getElementById('course-cert').value),
                schedule: parseInt(document.getElementById('course-schedule').value),
                desc: document.getElementById('course-desc').value
            };

            if (id) {
                const idx = courses.findIndex(c => c.id === id);
                courses[idx] = newObj;
            } else {
                courses.push(newObj);
                selectedCourseIds.push(newObj.id);
            }

            localStorage.setItem('spk_kursus_data', JSON.stringify(courses));
            renderAdminTable();
            renderAlternativesGrid();
            closeModal('modal-course');
        }

        function deleteCourse(id) {
            if (courses.length <= 2) {
                alert('Minimal harus tersisa 2 program kursus dalam sistem.');
                return;
            }
            if (confirm('Hapus program kursus ini?')) {
                courses = courses.filter(c => c.id !== id);
                selectedCourseIds = selectedCourseIds.filter(item => item !== id);
                localStorage.setItem('spk_kursus_data', JSON.stringify(courses));
                renderAdminTable();
                renderAlternativesGrid();
            }
        }

        function updateAnnouncement() {
            const title = document.getElementById('admin-news-title').value;
            const desc = document.getElementById('admin-news-desc').value;
            document.getElementById('banner-title').innerText = title;
            document.getElementById('banner-desc').innerText = desc;
            alert('Informasi pengumuman berhasil diperbarui pada halaman peserta.');
        }

        // ==================== MODAL HELPERS ====================
        function openModal(id) {
            const el = document.getElementById(id);
            el.classList.remove('hidden');
            el.classList.add('flex');
        }

        function closeModal(id) {
            const el = document.getElementById(id);
            el.classList.add('hidden');
            el.classList.remove('flex');
        }

        // Jalankan inisialisasi langsung saat DOM siap di dalam iframe Streamlit
        if (document.readyState === 'loading') {
            document.addEventListener('DOMContentLoaded', initApp);
        } else {
            initApp();
        }
    </script>
</body>
</html>"""

    # Gunakan components.html agar seluruh tag <script> (Tailwind, Chart.js, initApp) berjalan normal
    components.html(html_code, height=1300, scrolling=True)

if __name__ == "__main__":
    main()