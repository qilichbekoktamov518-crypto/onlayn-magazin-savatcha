import pandas as pd

savatcha_mahsulotlari = [
    {
        "Buyurtma_ID": 1001,
        "Mijoz_Ismi": "O'ktamov Qilichbek",
        "Mahsulot_Nomi": "iPhone 15",
        "Narxi_USD": 1000,
        "Soni": 1,
        "Jami_Summa_USD": 1000,
        "Sana": "2026-08-01"
    },
    {
        "Buyurtma_ID": 1001,
        "Mijoz_Ismi": "Ali Valiyev",
        "Mahsulot_Nomi": "iPhone 17",
        "Narxi_USD": 20,
        "Soni": 2,
        "Jami_Summa_USD": 40,
        "Sana": "2026-08-01"
    },
    {
        "Buyurtma_ID": 1002,
        "Mijoz_Ismi": "Olim Eshonov",
        "Mahsulot_Nomi": "Samsung Galaxy S24",
        "Narxi_USD": 950,
        "Soni": 1,
        "Jami_Summa_USD": 950,
        "Sana": "2026-08-02"
    }
]

df = pd.DataFrame(savatcha_mahsulotlari)

fayl_nomi = "onlayn_magazin_savatcha.xlsx"
df.to_excel(fayl_nomi, index=False)

print(f"Ma'lumotlar muvaffaqiyatli '{fayl_nomi}' fayliga yuklandi!")
