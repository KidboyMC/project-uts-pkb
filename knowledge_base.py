from typing import List, Dict, Any

def get_questionnaire_map() -> Dict[str, str]:
    """
    Basis Pengetahuan 1: Kuesioner
    Memetakan setiap pertanyaan ke tipe RIASEC-nya (R, I, A, S, E, C).
    """
    return {
        # R - Realistic
        "Saya suka bekerja dengan kendaraan": "R",
        "Saya suka bekerja di luar ruangan": "R",
        "Saya suka membangun sesuatu": "R",
        "Saya suka menyusun sesuatu atau merakit sesuatu": "R",
        "Saya suka memasak": "R",
        "Saya orang yang praktis": "R",
        "Saya suka merawat hewan": "R",
        
        # I - Investigative
        "Saya suka mengerjakan teka-teki": "I",
        "Saya memiliki kemampuan matematika yang bagus": "I",
        "Saya suka melakukan eksperimen": "I",
        "Saya pandai bekerja secara mandiri": "I",
        "Saya menyukai sains": "I",
        "Saya suka mencoba mencari tahu bagaimana segala sesuatu bekerja": "I",
        "Saya suka menganalisis sesuatu (masalah/situasi)": "I",
        
        # A - Artistic
        "Saya suka bermain alat musik atau menyanyi": "A",
        "Saya suka bermain peran dalam drama": "A",
        "Saya suka menggambar": "A",
        "Saya suka membaca tentang seni dan musik": "A",
        "Saya menikmati penulisan kreatif": "A",
        "Saya adalah orang yang kreatif": "A",
        
        # S - Social
        "Saya tertarik untuk menyembuhkan orang": "S",
        "Saya senang belajar budaya lain": "S",
        "Saya suka berdiskusi tentang permasalahan-permasalahan": "S",
        "Saya suka bekerja dalam tim": "S",
        "Saya suka membantu orang": "S",
        "Saya suka mengajar atau melatih orang": "S",
        "Saya suka mencoba membantu orang menyelesaikan masalah mereka": "S",
        
        # E - Enterprising
        "Saya suka menjual sesuatu": "E",
        "Saya bisa cepat mengambil tanggung jawab baru": "E",
        "Saya ingin memulai bisnis saya sendiri": "E",
        "Saya suka memimpin": "E",
        "Saya orang yang ambisius, saya menetapkan tujuan untuk diri saya sendiri": "E",
        "Saya suka berpidato": "E",
        "Saya suka mencoba untuk mempengaruhi atau membujuk orang": "E",
        
        # C - Conventional
        "Saya suka bekerja dengan angka atau bagan": "C",
        "Saya suka mengikuti intruksi yang jelas": "C",
        "Saya tidak keberatan bekerja 8 jam per hari di dalam ruangan": "C",
        "Saya memperhatikan detail": "C",
        "Saya suka melakukan pengarsipan atau mengetik": "C",
        "Saya pandai menyimpan catatan pekerjaan saya": "C",
        "Saya suka mengatur sesuatu (berkas, meja/kantor)": "C",
        "Saya ingin bekerja di dalam kantor": "C"
    }

def get_major_rules() -> List[Dict[str, Any]]:
    """
    Basis Pengetahuan 2: Aturan Jurusan
    Memetakan kombinasi Tipe RIASEC (fakta) ke Rekomendasi Jurusan (kesimpulan).
    """
    return [
        # Kombinasi 2 Tipe
        {'if': ['dominant_I', 'dominant_R'], 'then': 'Teknik Informatika'},
        {'if': ['dominant_I', 'dominant_R'], 'then': 'Ilmu Komputer'},
        {'if': ['dominant_I', 'dominant_R'], 'then': 'Teknik Elektro'},
        
        {'if': ['dominant_R', 'dominant_A'], 'then': 'Arsitektur'},
        {'if': ['dominant_R', 'dominant_A'], 'then': 'Desain Produk'},
        
        {'if': ['dominant_I', 'dominant_S'], 'then': 'Pendidikan Dokter'},
        {'if': ['dominant_I', 'dominant_S'], 'then': 'Psikologi (Saintek)'},
        
        {'if': ['dominant_S', 'dominant_A'], 'then': 'Ilmu Komunikasi'},
        {'if': ['dominant_S', 'dominant_A'], 'then': 'Desain Komunikasi Visual (DKV)'},
        {'if': ['dominant_S', 'dominant_A'], 'then': 'Sastra & Budaya'},
        
        {'if': ['dominant_S', 'dominant_E'], 'then': 'Ilmu Hukum'},
        {'if': ['dominant_S', 'dominant_E'], 'then': 'Hubungan Internasional'},
        {'if': ['dominant_S', 'dominant_E'], 'then': 'Manajemen (SDM)'},
        
        {'if': ['dominant_E', 'dominant_C'], 'then': 'Manajemen Bisnis'},
        {'if': ['dominant_E', 'dominant_C'], 'then': 'Akuntansi'},
        {'if': ['dominant_E', 'dominant_C'], 'then': 'Perbankan & Keuangan'},
        
        {'if': ['dominant_C', 'dominant_I'], 'then': 'Statistika'},
        {'if': ['dominant_C', 'dominant_I'], 'then': 'Sistem Informasi'},
        
        {'if': ['dominant_R', 'dominant_C'], 'then': 'Teknik Sipil'},
        {'if': ['dominant_R', 'dominant_C'], 'then': 'Manajemen Logistik'},
        {'if': ['dominant_R', 'dominant_C'], 'then': 'Perencanaan Wilayah & Kota'},
        
        # Aturan untuk Tipe Sangat Dominan (jika hanya 1 yang menonjol)
        {'if': ['dominant_A'], 'then': 'Seni Murni'},
        {'if': ['dominant_S'], 'then': 'Ilmu Kesejahteraan Sosial'},
        {'if': ['dominant_I'], 'then': 'Fisika / Matematika Murni'},
        {'if': ['dominant_R'], 'then': 'Teknik Mesin'},
        {'if': ['dominant_E'], 'then': 'Kewirausahaan (Entrepreneurship)'},
        {'if': ['dominant_C'], 'then': 'Administrasi Perkantoran / Perpustakaan'},
    ]