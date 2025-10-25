from typing import Set, List, Dict, Any

debug_mode = False

class ExpertSystem:
    # Kelas ini bertanggung jawab sebagai Mesin Inferensi (Inference Engine), menyimpan aturan (rules) dan fakta (facts) serta menjalankan logika forward chaining.
    def __init__(self, rules: List[Dict[str, Any]]):
        #Inisialisasi mesin inferensi.
        self.rules = rules
        self.facts: Set[str] = set()

    def add_facts(self, facts_list: List[str]) -> None:
        # Menambahkan fakta awal (dari user) ke dalam memori (fact base). Menggunakan set.update() untuk efisiensi.
        self.facts.update(facts_list)
        if(debug_mode == True): print(f"\nFakta Awal (Tipe Dominan): {self.facts}")

    def run(self) -> List[str]:
        # Menjalankan proses forward chaining. Looping akan terus berjalan sampai tidak ada aturan baru yang bisa diaktifkan.
        if(debug_mode == True): print("\n--- Proses Inferensi (Forward Chaining) Dimulai ---")
        newly_derived_facts: List[str] = []
        
        while True:
            aturan_baru_ditemukan = False
            for rule in self.rules:
                # Cek apakah semua kondisi ('if') ada di dalam set fakta
                semua_kondisi_terpenuhi = all(kondisi in self.facts for kondisi in rule['if'])
                
                # Jika terpenuhi DAN kesimpulannya ('then') belum menjadi fakta
                if semua_kondisi_terpenuhi and rule['then'] not in self.facts:
                    fakta_baru = rule['then']
                    
                    if(debug_mode == True): print(f"-> Aturan Ditemukan: JIKA ({' DAN '.join(rule['if'])}) MAKA [{fakta_baru}]")
                    
                    # Tambahkan kesimpulan sebagai fakta baru
                    self.facts.add(fakta_baru)
                    newly_derived_facts.append(fakta_baru)
                    aturan_baru_ditemukan = True

            # Jika tidak ada aturan baru yang ditemukan dalam satu iterasi penuh, hentikan proses
            if not aturan_baru_ditemukan:
                break
        
        if(debug_mode == True): print("--- Proses Inferensi Selesai ---")
        # Mengembalikan hanya fakta-fakta yang baru didapat (rekomendasi)
        return newly_derived_facts