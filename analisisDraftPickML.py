import random
import time   

# --- 1. STRUKTUR DATA ---
ROLE_HERO = ("Assassin", "Fighter", "Mage", "Marksman", "Support", "Tank")


banned_heroes = set()

my_team_picks = []

database_hero = ["Fanny", "Chou", "Kagura", "Beatrix", "Estes", "Tigreal", "Ling", "Pharsa", "Claude", "Grock"]


def tampilkan_header():
    """Fungsi untuk menampilkan judul aplikasi"""
    print("\n" + "=" * 45)
    print("🤖 AI DRAFT PICK ASSISTANT - MOBILE LEGENDS")
    print("=" * 45)


def main():
    # --- 2. STRUKTUR KONTROL (Perulangan While) ---
    while True:
        tampilkan_header()
        print("Menu Utama:")
        print("1. Banned Hero")
        print("2. Pick Hero untuk Tim")
        print("3. Lihat Status Draft Saat Ini")
        print("4. Minta Rekomendasi AI (Gacha Hero)")
        print("5. Lihat Daftar Role (Tuple)")
        print("6. Keluar")
        
        pilihan = input("\nMasukkan pilihan (1-6): ")
        
        # --- 3. STRUKTUR KONTROL (Percabangan If/Elif/Else) ---
        if pilihan == '1':
            hero_ban = input("Masukkan nama hero yang di-banned: ").capitalize()
            banned_heroes.add(hero_ban)
            print(f"[!] {hero_ban} berhasil masuk ke daftar BANNED.")
            
        elif pilihan == '2':
            if len(my_team_picks) >= 5:
                print("[-] Slot tim sudah penuh (Maksimal 5 hero)!")
            else:
                hero_pick = input("Masukkan nama hero yang di-pick: ").capitalize()
                
                if hero_pick in banned_heroes:
                    print(f"[-] DILARANG! {hero_pick} sedang di-banned.")
                else:
                    my_team_picks.append(hero_pick)
                    print(f"[+] {hero_pick} berhasil bergabung ke tim!")
                    
        elif pilihan == '3':
            print("\n--- STATUS DRAFT ---")
            print(f"Banned Heroes (Set): {banned_heroes}")
            print("My Team Picks (List):")
            for i in range(len(my_team_picks)):
                print(f"  {i+1}. {my_team_picks[i]}")
                
        elif pilihan == '4':
            print("AI sedang menganalisis komposisi tim yang cocok...")
            time.sleep(1.5) 
            
            hero_tersedia = [h for h in database_hero if h not in banned_heroes and h not in my_team_picks]
            
            if hero_tersedia:
                rekomendasi = random.choice(hero_tersedia) 
                print(f"💡 REKOMENDASI AI: Coba gunakan '{rekomendasi}'")
            else:
                print("💡 REKOMENDASI AI: Semua hero di database sudah habis/di-banned.")
                
        elif pilihan == '5':
            print("\n--- DAFTAR ROLE (TUPLE) ---")
            for role in ROLE_HERO:
                print(f"- {role}")
                
        elif pilihan == '6':
            print("Terima kasih sudah menggunakan AI Draft Pick Assistant! Good luck di Land of Dawn!")
            break 
            
        else:
            print("[-] Pilihan tidak dikenali. Silakan coba lagi.")

if __name__ == "__main__":
    main()