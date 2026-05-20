import os
import re

def clean_and_parse_tsrs2():
    # 1. Aşama: Metni Temizle (Sayfa numaralarını kaldır)
    with open('TSRS_2_RAW.txt', 'r', encoding='utf-8') as f:
        content = f.read()
        
    clean_content = re.sub(r'\n--- SAYFA \d+ ---\n\n\s*\d+\s*\n', '\n', content)
    clean_content = re.sub(r'\n--- SAYFA \d+ ---\n', '\n', clean_content)
    
    with open('TSRS_2_CLEAN.txt', 'w', encoding='utf-8') as f:
        f.write(clean_content)
        
    # 2. Aşama: Klasörleri oluştur ve Maddeleri Ayrıştır
    base_dir = "TSRS_Madde_Madde"
    tsrs2_dir = os.path.join(base_dir, "TSRS_2_Maddeler")
    os.makedirs(tsrs2_dir, exist_ok=True)
    
    with open('TSRS_2_CLEAN.txt', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    current_article = 0
    article_lines = []
    
    # "Amaç" başlığından sonrasını okumak için
    start_parsing = False
    for line in lines:
        if line.strip() == "Amaç" and not start_parsing:
            start_parsing = True
            continue
            
        if not start_parsing:
            continue
            
        # Sayı ve boşluk ile başlayan satır (örn: "1 ", "12 ")
        match = re.match(rf'^({current_article + 1})\s+', line)
        if match:
            if current_article > 0 and article_lines:
                filename = os.path.join(tsrs2_dir, f"TSRS2_Madde_{current_article}.txt")
                with open(filename, 'w', encoding='utf-8') as out_f:
                    out_f.writelines(article_lines)
            
            current_article += 1
            article_lines = [line]
            print(f"TSRS 2 Madde {current_article} bulundu.")
        elif current_article > 0:
            if re.match(r'^Ek [A-Z]', line.strip()):
                break
            article_lines.append(line)
            
    if current_article > 0 and article_lines:
        filename = os.path.join(tsrs2_dir, f"TSRS2_Madde_{current_article}.txt")
        with open(filename, 'w', encoding='utf-8') as out_f:
            out_f.writelines(article_lines)
            
    print(f"TSRS 2 için Toplam {current_article} madde ayrıştırıldı ve kaydedildi.")

if __name__ == "__main__":
    clean_and_parse_tsrs2()
