
"""Database informasi penyakit daun padi."""
import sqlite3
import json
from roles.data_engineer import DB_PATH


DISEASES = [
    {
        "disease_code": "BLAST",
        "disease_name": "Blast",
        "description": (
            "Penyakit blas merupakan penyakit pada tanaman padi "
            "yang dapat menyerang daun dan bagian tanaman lainnya."
        ),
        "symptoms": [
            "Bercak berbentuk belah ketupat atau seperti gelendong.",
            "Bagian tengah bercak dapat berwarna abu-abu.",
            "Tepi bercak biasanya berwarna cokelat.",
            "Bercak dapat membesar dan menyatu."
        ],
        "causes": (
            "Disebabkan oleh jamur Pyricularia oryzae "
            "(Magnaporthe oryzae)."
        ),
        "effects": (
            "Kerusakan daun mengurangi luas permukaan fotosintesis. "
            "Infeksi pada bagian tanaman lain dapat mengganggu "
            "pembentukan gabah dan menurunkan hasil panen."
        ),
        "solutions": [
            "Gunakan varietas padi tahan yang sesuai dengan wilayah.",
            "Gunakan benih sehat dan lakukan pemantauan tanaman.",
            "Hindari pemupukan nitrogen secara berlebihan.",
            "Konsultasikan pengendalian lebih lanjut dengan penyuluh."
        ]
    },
    {
        "disease_code": "BROWN_SPOT",
        "disease_name": "Brown Spot",
        "description": (
            "Brown Spot atau bercak cokelat merupakan penyakit "
            "pada padi yang ditandai munculnya bercak cokelat "
            "pada permukaan daun."
        ),
        "symptoms": [
            "Bercak berbentuk bulat atau oval.",
            "Bercak berwarna cokelat.",
            "Bagian tengah bercak dapat terlihat lebih pucat.",
            "Bercak dapat bertambah banyak saat serangan berat."
        ],
        "causes": (
            "Umumnya disebabkan oleh jamur Bipolaris oryzae."
        ),
        "effects": (
            "Kerusakan jaringan daun dapat mengurangi fotosintesis. "
            "Serangan berat dapat mengganggu pertumbuhan dan "
            "menurunkan hasil tanaman."
        ),
        "solutions": [
            "Gunakan benih sehat dan varietas yang sesuai.",
            "Jaga kesuburan tanah dan keseimbangan nutrisi.",
            "Lakukan pemantauan kondisi daun secara berkala.",
            "Konsultasikan penggunaan fungisida dengan penyuluh."
        ]
    },
    {
        "disease_code": "BACTERIAL_BLIGHT",
        "disease_name": "Bacterial Blight",
        "description": (
            "Bacterial Blight atau hawar daun bakteri merupakan "
            "penyakit bakteri yang menyerang tanaman padi, "
            "terutama pada bagian daun."
        ),
        "symptoms": [
            "Daun menguning dari ujung atau tepi.",
            "Muncul lesi memanjang pada daun.",
            "Bagian daun yang terinfeksi dapat mengering.",
            "Tanaman muda dapat mengalami gejala layu."
        ],
        "causes": (
            "Disebabkan oleh bakteri Xanthomonas oryzae pv. oryzae."
        ),
        "effects": (
            "Infeksi dapat menyebabkan jaringan daun mengering, "
            "mengurangi kemampuan fotosintesis, menghambat "
            "pertumbuhan, dan menurunkan hasil panen."
        ),
        "solutions": [
            "Gunakan varietas tahan yang direkomendasikan.",
            "Gunakan benih sehat dan jaga kebersihan lahan.",
            "Hindari pemupukan nitrogen berlebihan.",
            "Pantau penyebaran gejala dan konsultasikan dengan penyuluh."
        ]
    },
    {
        "disease_code": "LEAF_SMUT",
        "disease_name": "Leaf Smut",
        "description": (
            "Leaf Smut atau gosong daun merupakan penyakit "
            "pada daun padi yang ditandai munculnya bercak "
            "atau garis kecil berwarna gelap."
        ),
        "symptoms": [
            "Muncul bintik kecil berwarna gelap.",
            "Bercak dapat terlihat seperti titik gosong.",
            "Gejala dapat ditemukan pada permukaan daun.",
            "Perlu dibedakan dari penyakit bercak lainnya."
        ],
        "causes": (
            "Umumnya disebabkan oleh jamur Entyloma oryzae."
        ),
        "effects": (
            "Infeksi menyebabkan kerusakan jaringan daun. "
            "Dampaknya bergantung pada tingkat serangan "
            "dan kondisi tanaman."
        ),
        "solutions": [
            "Gunakan benih sehat.",
            "Jaga kebersihan lahan pertanian.",
            "Pantau perkembangan bercak pada daun.",
            "Konsultasikan diagnosis dan pengendalian dengan penyuluh."
        ]
    }
]


def initialize_disease_database():
    """Membuat tabel dan memasukkan informasi empat penyakit."""

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS disease_information (
                disease_code TEXT PRIMARY KEY,
                disease_name TEXT NOT NULL,
                description TEXT NOT NULL,
                symptoms TEXT NOT NULL,
                causes TEXT NOT NULL,
                effects TEXT NOT NULL,
                solutions TEXT NOT NULL
            )
        """)

        for disease in DISEASES:
            conn.execute("""
                INSERT OR REPLACE INTO disease_information (
                    disease_code,
                    disease_name,
                    description,
                    symptoms,
                    causes,
                    effects,
                    solutions
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                disease["disease_code"],
                disease["disease_name"],
                disease["description"],
                json.dumps(disease["symptoms"], ensure_ascii=False),
                disease["causes"],
                disease["effects"],
                json.dumps(disease["solutions"], ensure_ascii=False)
            ))


def get_disease_information(disease_name):
    """Mengambil informasi penyakit berdasarkan hasil prediksi."""

    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row

        row = conn.execute("""
            SELECT * FROM disease_information
            WHERE LOWER(disease_name) = LOWER(?)
        """, (disease_name,)).fetchone()

    if row is None:
        return None

    result = dict(row)
    result["symptoms"] = json.loads(result["symptoms"])
    result["solutions"] = json.loads(result["solutions"])

    return result
