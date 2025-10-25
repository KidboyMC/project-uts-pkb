from typing import List, Dict, Set
from engine import ExpertSystem
from knowledge_base import get_questionnaire_map, get_major_rules

def run_questionnaire(question_map: Dict[str, str]) -> List[str]:
    # Mengajukan kuesioner, menghitung skor, dan menentukan 3 tipe dominan. Ini adalah langkah pengumpulan fakta.
    print("--- Kuesioner Penentuan Minat (Jawab 'y' untuk YA, 't' untuk TIDAK) ---")

    all_types: Set[str] = set(question_map.values())
    scores: Dict[str, int] = {code: 0 for code in all_types}
    
    total_questions = len(question_map)
    for i, (question, riasec_type) in enumerate(question_map.items()):     
        # Loop validasi input
        while True:
            answer = input(f"[{i+1}/{total_questions}] {question}? (y/t): ").lower().strip()
            if answer in ("y", "ya"):
                scores[riasec_type] += 1
                break
            elif answer in ("t", "tidak"):
                break
            else:
                print("Input tidak valid. Harap jawab 'y' atau 't'.")
    
    # Urutkan skor dari tertinggi ke terendah
    sorted_scores = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    
    print("\n--- Hasil Skoring RIASEC (Realistic, Investigative, Artistic, Social, Enterprising, Conventional) Anda ---")
    for code, score in sorted_scores:
        print(f"Tipe {code}: {score} poin")
        
    # Ambil 3 tipe teratas
    top_3_codes = [item[0] for item in sorted_scores[:3]]
    
    # Ubah menjadi format fakta yang dikenali mesin inferensi
    initial_facts = [f"dominant_{code}" for code in top_3_codes]
    
    return initial_facts

def display_results(rekomendasi: List[str]) -> None:
    # Menampilkan hasil akhir rekomendasi kepada pengguna.
    print("\n----------------- HASIL REKOMENDASI JURUSAN -----------------")
    if rekomendasi:
        print("Berdasarkan profil minat Anda, jurusan yang direkomendasikan adalah:")
        # Gunakan set() untuk menghilangkan duplikat jika ada
        for jurusan in sorted(list(set(rekomendasi))):
            print(f"- {jurusan}")
    else:
        print("Maaf, tidak ada rekomendasi spesifik yang cocok dengan kombinasi unik Anda.")
    print("-------------------------------------------------------------------")

def main_orchestrator():
    # Main function
    print("=========================================================")
    print("   SELAMAT DATANG DI SISTEM PAKAR REKOMENDASI JURUSAN    ")
    print("=========================================================")
    
    # 1. Setup: Ambil semua aturan (kuesioner & jurusan)
    question_map = get_questionnaire_map()
    major_rules = get_major_rules()
    
    # 2. Setup: Buat instance mesin inferensi
    engine = ExpertSystem(major_rules)
    
    # 3. Get Facts: Jalankan kuesioner untuk mengumpulkan fakta (skor RIASEC)
    initial_facts = run_questionnaire(question_map)
    
    # 4. Add Facts: Masukkan fakta (skor) ke dalam mesin
    engine.add_facts(initial_facts)
    
    # 5. Run Engine: Jalankan proses inferensi (forward chaining)
    rekomendasi = engine.run()
    
    # 6. Display Results: Tampilkan hasil
    display_results(rekomendasi)


# Menjalankan program utama
if __name__ == "__main__":
    main_orchestrator()