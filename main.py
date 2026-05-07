from database import create_tables, add_lead,get_all_leads
def show_menu():
    print("\n--- Smart Sales Workflow Engine ---")
    print("1. Lead ekle")
    print("2. Leadleri listele")
    print("3. Lead puanla")
    print("4. Durum güncelle")
    print("5. Raporları göster")
    print("6. Çıkış")


def main():
    create_tables()
    while True:
        show_menu()
        choice = input("Seçiminiz: ")

        if choice == "1":
            name = input("Müşteri adı: ")
            company = input("Şirket adı: ")
            sector = input("Sektör: ")
            budget = int(input("Bütçe: "))
            urgency = input("Aciliyet (Low/Medium/High): ")

            add_lead(name, company, sector, budget, urgency)
            print("Lead başarıyla eklendi.")
        elif choice == "2":
            leads = get_all_leads()

            if len(leads) == 0:
                print("Henüz kayıtlı lead yok.")
            else:
                print("\n--- Lead Listesi ---")
                for lead in leads:
                    print(
                        f"ID: {lead[0]} | "
                        f"Müşteri: {lead[1]} | "
                        f"Şirket: {lead[2]} | "
                        f"Sektör: {lead[3]} | "
                        f"Bütçe: {lead[4]} TL | "
                        f"Aciliyet: {lead[5]} | "
                        f"Durum: {lead[6]} | "
                        f"Skor: {lead[7]} | "
                        f"Öncelik: {lead[8]} | "
                        f"Atanan: {lead[9]}"
                    )
        elif choice == "3":
            print("Lead scoring özelliği yakında eklenecek.")
        elif choice == "4":
            print("Durum güncelleme özelliği yakında eklenecek.")
        elif choice == "5":
            print("Raporlama özelliği yakında eklenecek.")
        elif choice == "6":
            print("Program kapatılıyor...")
            break
        else:
            print("Geçersiz seçim. Lütfen tekrar deneyin.")


main()