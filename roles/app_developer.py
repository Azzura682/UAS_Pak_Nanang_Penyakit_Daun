"""APP DEVELOPER
Antarmuka Streamlit responsif dan integrasi prediksi + database.
"""
from pathlib import Path
import streamlit as st
from PIL import Image
from roles.ml_engineer import load_model, predict_image
from show_metrics import read_metrics
from roles.data_engineer import save_prediction, DB_PATH, get_connection

ROOT = Path(__file__).resolve().parents[1]

CLASS_INFO = {
    "Blast": {
        "name": "Penyakit blas",
        "cause": "Disebabkan oleh jamur Pyricularia oryzae (Magnaporthe oryzae).",
        "meaning": "Penyakit penting pada padi yang dapat menyerang daun dan bagian tanaman lain. Infeksi berat dapat mengurangi kemampuan tanaman menghasilkan gabah.",
        "symptoms": ["Bercak berbentuk belah ketupat atau gelendong", "Bagian tengah bercak dapat berwarna abu-abu dengan tepi cokelat", "Bercak dapat membesar dan menyatu"],
        "handling": ["Gunakan varietas tahan yang direkomendasikan setempat.", "Seimbangkan pemupukan dan hindari nitrogen berlebihan.", "Pantau pertanaman dan konsultasikan pengendalian kepada penyuluh."]
    },
    "Brown Spot": {
        "name": "Penyakit bercak cokelat",
        "cause": "Umumnya disebabkan oleh jamur Bipolaris oryzae.",
        "meaning": "Penyakit jamur pada padi yang dapat menyerang daun dan bagian tanaman lainnya.",
        "symptoms": ["Bercak bulat atau oval berwarna cokelat", "Bercak dapat memiliki pusat lebih pucat", "Pada serangan berat, banyak bercak muncul pada daun"],
        "handling": ["Gunakan benih sehat dan varietas yang sesuai.", "Jaga kesuburan tanah dan keseimbangan nutrisi.", "Konfirmasikan diagnosis sebelum memilih perlakuan fungisida."]
    },
    "Bacterial Blight": {
        "name": "Penyakit hawar daun bakteri",
        "cause": "Disebabkan oleh bakteri Xanthomonas oryzae pv. oryzae.",
        "meaning": "Penyakit bakteri pada padi yang dapat menyebabkan hawar pada tepi daun dan mengganggu pertumbuhan tanaman.",
        "symptoms": ["Daun menguning dari ujung atau tepi", "Lesi memanjang dengan bagian mengering", "Tanaman muda dapat mengalami layu"],
        "handling": ["Gunakan varietas tahan yang sesuai wilayah.", "Hindari pemupukan nitrogen berlebihan.", "Gunakan benih sehat dan konsultasikan pengendalian dengan penyuluh."]
    },
    "Leaf Smut": {
        "name": "Penyakit gosong daun",
        "cause": "Umumnya dikaitkan dengan jamur Entyloma oryzae.",
        "meaning": "Penyakit daun padi yang ditandai bintik atau garis kecil gelap pada permukaan daun.",
        "symptoms": ["Bintik atau garis kecil berwarna gelap", "Lesi tampak seperti titik gosong", "Gejala perlu dibedakan dari bercak penyakit lain"],
        "handling": ["Pantau perubahan gejala pada daun lain.", "Jaga kebersihan lahan dan gunakan benih sehat.", "Minta konfirmasi penyuluh bila gejala meluas."]
    },
    "Healthy": {
        "name": "Daun tampak sehat",
        "cause": "Tidak ada penyebab penyakit yang diprediksi sebagai kelas teratas.",
        "meaning": "Foto paling mirip dengan kelas daun sehat yang dipelajari model. Ini tidak menjamin tanaman bebas dari semua penyakit, hama, atau kekurangan nutrisi.",
        "symptoms": ["Tidak tampak bercak khas yang jelas", "Warna daun relatif merata", "Foto tidak menggantikan pemeriksaan seluruh tanaman"],
        "handling": ["Lanjutkan pemantauan berkala.", "Periksa sisi bawah daun dan batang.", "Ambil foto ulang bila muncul perubahan."]
    }
}

def render_about():
    st.markdown("""
    <div class="project-panel">
      <div class="project-kicker">P03 · COMPUTER VISION · ★★★☆☆</div>
      <h2>Deteksi Penyakit Daun Padi dari Foto</h2>
      <p class="project-desc">Aplikasi mobile-friendly yang menerima foto daun padi dan mengklasifikasikan penyakit menggunakan CNN transfer learning.</p>
      <hr>
      <div class="section-label">DESKRIPSI APLIKASI</div>
      Aplikasi menerima foto dari kamera atau galeri, kemudian menampilkan prediksi, pengertian penyakit, gejala, penyebab, dan penanganan awal.
      <div class="section-label">STACK TEKNOLOGI</div>
      Python · TensorFlow/Keras · MobileNetV2 · Streamlit
      <div class="section-label">DATASET</div>
      Rice Leaf Disease dataset dari Kaggle. Dataset ditempatkan dalam folder per kelas dan diperiksa sebelum training.
      <div class="section-label">SCOPE & PEMBATASAN</div>
      <ul>
        <li>Empat kelas penyakit: Blast, Brown Spot, Bacterial Blight, Leaf Smut.</li>
        <li>MobileNetV2 pretrained ImageNet dan fine-tuning.</li>
        <li>Augmentasi flip, rotasi, dan zoom.</li>
        <li>Evaluasi accuracy, F1-score per kelas, dan confusion matrix.</li>
        <li>Healthy dan Bukan Padi adalah kelas pendukung, bukan kelas penyakit tambahan.</li>
      </ul>
      <div class="section-label">KONTRIBUSI ILMIAH</div>
      Evaluasi MobileNetV2 untuk deteksi penyakit padi, analisis dampak augmentasi, serta diskusi kelayakan penggunaan pada perangkat mobile dengan sumber daya terbatas.
    </div>
    """, unsafe_allow_html=True)

def render_evaluation():
    """Tampilkan evaluasi tersimpan tanpa memuat atau melatih ulang model."""
    st.subheader("Evaluasi Model")
    st.caption("Metrik dari laporan training yang tersimpan, bukan skor prediksi satu foto.")
    reports = sorted((ROOT / "reports").glob("*_classification_report.json"))
    if not reports:
        st.info("Belum ada laporan evaluasi yang tersimpan.")
        return
    path = st.selectbox("Pilih laporan eksperimen", reports,
                        format_func=lambda p: p.name.replace("_classification_report.json", ""))
    try:
        metrics = read_metrics(path)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        st.error(f"Laporan tidak dapat dibaca: {exc}")
        return
    st.caption(f"Augmentation: {metrics['augmentation']} | "
               f"Sampel evaluasi: {metrics['support']}")
    cols = st.columns(3)
    cols[0].metric("Accuracy", f"{metrics['accuracy']:.2%}")
    cols[1].metric("Macro F1", f"{metrics['macro_f1']:.2%}")
    cols[2].metric("Weighted F1", f"{metrics['weighted_f1']:.2%}")
    st.markdown("### Precision, Recall dan F1-score per kelas")
    st.dataframe([
        {"Kelas": row["class"], "Precision": f"{row['precision']:.2%}",
         "Recall": f"{row['recall']:.2%}", "F1-score": f"{row['f1']:.2%}",
         "Support": row["support"],
         "Status": "Tidak teruji" if row["support"] == 0 else "Ada sampel aktual"}
        for row in metrics["classes"]
    ], use_container_width=True)
    st.caption("Macro F1: rata-rata F1 tiap kelas dengan bobot sama. "
               "Weighted F1: rata-rata F1 berbobot jumlah sampel aktual.")
    missing = [row["class"] for row in metrics["classes"] if row["support"] == 0]
    if missing:
        st.warning("Tidak ada sampel aktual untuk: " + ", ".join(missing)
                   + ". F1 nol pada kelas tersebut tidak membuktikan performa pada data baru.")
    st.info("Laporan lama berasal dari validation set, bukan test set independen. "
            "Pada kode training asli, pengaturan shuffle training dan validation berbeda; "
            "evaluasi lama berisiko tumpang tindih. Metrik ini ditampilkan apa adanya, "
            "bukan hasil evaluasi ulang atau bukti generalisasi empat kelas.")


def render_history():
    if not DB_PATH.exists():
        st.info("Belum ada riwayat prediksi.")
        return
    conn = get_connection()
    rows = conn.execute(
        """SELECT image_name, predicted_class, confidence, accepted, created_at
           FROM prediction_history ORDER BY id DESC LIMIT 20"""
    ).fetchall()
    conn.close()
    if rows:
        st.dataframe([{"Foto": r[0], "Prediksi": r[1], "Skor": f"{r[2]*100:.1f}%",
                       "Status": "Diterima" if r[3] else "Perlu foto ulang", "Waktu": r[4]}
                      for r in rows], use_container_width=True)
    else:
        st.info("Belum ada riwayat prediksi.")

def run_app():
    st.set_page_config(page_title="P03 Rice Leaf Care", page_icon="🌾", layout="centered")
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@600;700;800&display=swap');
    html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
    .stApp{background:#f4f8f1;color:#173629}
    .block-container{max-width:900px;padding:1rem .8rem 2rem}
    .hero{background:linear-gradient(120deg,#103d2a,#287448);color:white;padding:1.5rem 1.4rem;border-radius:20px;margin-bottom:1rem}
    .hero h1{font-family:'Manrope',sans-serif;font-size:2rem;margin:0}
    .hero p{margin:.5rem 0 0}
    .project-panel{background:#10131b;color:#d5e3ff;padding:1.2rem;border-radius:16px;border:1px solid #293247;line-height:1.7}
    .project-panel h2{color:#fff;margin:.2rem 0}
    .project-kicker,.section-label{font-family:monospace;letter-spacing:.18em;color:#7da7ff;font-size:.75rem;margin:1rem 0 .45rem}
    .project-desc{font-size:1.05rem;color:#b9cfff}
    .project-panel hr{border-color:#293247}
    .card{background:white;border:1px solid #e0e9dd;border-radius:16px;padding:1rem;margin:.6rem 0}
    .muted{color:#5b7063}
    @media(max-width:640px){.block-container{padding:.6rem}.hero{padding:1.1rem}.hero h1{font-size:1.55rem}.project-panel{padding:1rem}}
    footer{visibility:hidden}
    </style>
    """, unsafe_allow_html=True)

    with st.sidebar:
        st.markdown("## 🌾 P03 Rice Leaf Care")
        page = st.radio("Navigasi", ["Deteksi", "Tentang Proyek", "Evaluasi Model", "Riwayat"])
        st.caption("MobileNetV2 · Streamlit")

    st.markdown('<div class="hero"><h1>🌾 Rice Leaf Care</h1><p>Kenali gejala penyakit daun padi dari foto.</p></div>', unsafe_allow_html=True)

    if page == "Tentang Proyek":
        render_about()
        return
    if page == "Evaluasi Model":
        render_evaluation()
        return
    if page == "Riwayat":
        st.subheader("Riwayat pemeriksaan")
        render_history()
        return

    st.subheader("Periksa daun padi")
    st.caption("Ambil foto langsung atau unggah foto dari galeri. Pastikan daun terlihat jelas dan pencahayaan cukup.")
    camera = st.camera_input("📸 Ambil foto daun padi")
    uploaded = st.file_uploader("Atau pilih foto (JPG/PNG)", type=["jpg", "jpeg", "png"])
    file = camera if camera is not None else uploaded

    model = load_model()
    if model is None:
        st.warning("Model belum tersedia. Aplikasi dan tampilan sudah dapat dijalankan, tetapi prediksi baru aktif setelah training selesai.")
        st.code("python run.py", language="powershell")
    if file is None:
        st.info("Silakan ambil foto atau pilih gambar untuk memulai pemeriksaan.")
        return
    try:
        image = Image.open(file).convert("RGB")
    except Exception:
        st.error("File tidak dapat dibaca. Gunakan gambar JPG atau PNG.")
        return
    st.image(image, caption="Foto yang akan diperiksa", use_container_width=True)
    if model is None:
        return

    with st.spinner("Model sedang menganalisis gambar..."):
        try:
            result = predict_image(model, image)
        except Exception as exc:
            st.error(f"Gagal memproses gambar: {exc}")
            return

    label = result["label"]
    score = result["score"]
    margin = score - result["second_score"]
    is_reject_class = label.strip().lower() in {"bukan padi", "non rice", "other", "unknown"}
    accepted = is_reject_class or (score >= 0.60 and margin >= 0.12)
    save_prediction(getattr(file, "name", "camera_upload"), label, score,
                    result["second_label"], result["second_score"], accepted)

    st.divider()
    st.subheader("🔍 Hasil deteksi otomatis")
    if is_reject_class:
        st.warning("Gambar terdeteksi sebagai bukan daun padi / di luar kelas diagnosis.")
        st.write("Silakan unggah foto daun padi yang jelas. Aplikasi tidak memberikan diagnosis penyakit untuk gambar ini.")
    elif not accepted:
        st.warning("Hasil belum cukup meyakinkan.")
        st.write(f"Prediksi sementara: **{label}** ({score*100:.1f}%). Ambil foto ulang dengan fokus dan cahaya yang lebih baik.")
        st.caption("Ambang skor bukan jaminan pendeteksian semua gambar asing. Gunakan kelas Bukan Padi yang beragam saat training.")
    else:
        info = CLASS_INFO.get(label)
        if info is None:
            st.warning(f"Model memprediksi kelas {label}, tetapi informasi penjelasannya belum disiapkan.")
        else:
            st.success(f"Prediksi: {info['name']}")
            st.metric("Skor model", f"{score*100:.1f}%")
            st.progress(score)
            st.markdown("### 📘 Pengertian")
            st.write(info["meaning"])
            left, right = st.columns(2)
            with left:
                st.markdown("### 🩺 Gejala umum")
                for item in info["symptoms"]:
                    st.markdown(f"- {item}")
            with right:
                st.markdown("### 🦠 Kemungkinan penyebab")
                st.write(info["cause"])
            st.markdown("### 🌱 Saran penanganan awal")
            for i, item in enumerate(info["handling"], 1):
                st.write(f"{i}. {item}")

    with st.expander("Lihat skor semua kelas"):
        for name, value in result["all_scores"].items():
            st.write(f"**{name}** — {value*100:.1f}%")
            st.progress(value)

    st.caption("Catatan: skor model bukan probabilitas diagnosis terkalibrasi. Hasil foto perlu dikonfirmasi dengan pemeriksaan lapangan/penyuluh pertanian.")
