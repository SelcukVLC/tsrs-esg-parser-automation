import os

def parse_ek_a_tsrs1():
    file_path = "TSRS_Madde_Madde/TSRS_1_Ekler/Ek_A/Ek_A_Tum.txt"
    out_dir = "TSRS_Madde_Madde/TSRS_1_Ekler/Ek_A/Terimler"
    os.makedirs(out_dir, exist_ok=True)
    
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    # Terimlerin başladığı satır indeksleri (0 tabanlı). 
    # Not: Satırlar view_file'da 1'den başlıyordu, kodda 0'dan başlar.
    # Intro: 0-2 (Ek A, Tanımlanan terimler, Bu ek...)
    # 3: Açıklama konusu
    # 6: Değer zinciri
    # 15: Genel amaçlı finansal raporlar
    # 28: Genel amaçlı finansal raporların asli kullanıcıları...
    # 33: Genel amaçlı finansal raporların kullanıcıları...
    # 37: İş modeli
    # 40: Mümkün olmama
    # 42: Önemli bilgi
    # 48: Raporlayan işletme
    # 50: Senaryo analizi
    # 52: Sürdürülebilirlikle ilgili finansal açıklamalar
    # 60: Türkiye Sürdürülebilirlik Raporlama Standartları
    
    boundaries = [
        (3, 6, "Açıklama_Konusu"),
        (6, 15, "Deger_Zinciri"),
        (15, 28, "Genel_Amacli_Finansal_Raporlar"),
        (28, 33, "Genel_Amacli_Finansal_Raporlarin_Asli_Kullanicilari"),
        (33, 37, "Genel_Amacli_Finansal_Raporlarin_Kullanicilari"),
        (37, 40, "Is_Modeli"),
        (40, 42, "Mumkun_Olmama"),
        (42, 48, "Onemli_Bilgi"),
        (48, 50, "Raporlayan_Isletme"),
        (50, 52, "Senaryo_Analizi"),
        (52, 60, "Surdurulebilirlikle_Ilgili_Finansal_Aciklamalar"),
        (60, len(lines), "Turkiye_Surdurulebilirlik_Raporlama_Standartlari")
    ]
    
    # Giriş kısmını kaydet
    with open(os.path.join(out_dir, "Giris.txt"), 'w', encoding='utf-8') as f:
        f.writelines(lines[0:3])
        
    for start, end, name in boundaries:
        term_lines = lines[start:end]
        with open(os.path.join(out_dir, f"Terim_{name}.txt"), 'w', encoding='utf-8') as f:
            f.writelines(term_lines)
            
    print("TSRS 1 Ek A terimlere ayrıştırıldı.")

if __name__ == "__main__":
    parse_ek_a_tsrs1()
