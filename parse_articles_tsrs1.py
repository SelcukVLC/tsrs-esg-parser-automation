import os
import re

def parse_tsrs1_articles():
    # Klasörleri oluştur
    base_dir = "TSRS_Madde_Madde"
    tsrs1_dir = os.path.join(base_dir, "TSRS_1_Maddeler")
    os.makedirs(tsrs1_dir, exist_ok=True)
    
    with open('TSRS_1_CLEAN.txt', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    current_article = 0
    article_lines = []
    
    # TOC'u atlamak için metnin başladığı yeri bul (örneğin "Amaç" başlığından sonrası)
    start_parsing = False
    for line in lines:
        if line.strip() == "Amaç" and not start_parsing:
            start_parsing = True
            continue
            
        if not start_parsing:
            continue
            
        # Yeni madde başlangıcı kontrolü (örn: "1 ", "2 ", "26 ")
        # Sadece beklenen bir sonraki maddeyi (current_article + 1) arıyoruz
        match = re.match(rf'^({current_article + 1})\s+', line)
        if match:
            # Önceki maddeyi kaydet (eğer varsa)
            if current_article > 0 and article_lines:
                filename = os.path.join(tsrs1_dir, f"TSRS1_Madde_{current_article}.txt")
                with open(filename, 'w', encoding='utf-8') as out_f:
                    out_f.writelines(article_lines)
            
            # Yeni maddeye geç
            current_article += 1
            article_lines = [line]
            print(f"Madde {current_article} bulundu.")
        elif current_article > 0:
            # Yeni bir madde başlamadıysa ve şu an bir maddenin içindeysek satırı ekle
            
            # Ekler kısmı gelirse dur (Ek A veya Ek B)
            if re.match(r'^Ek [A-Z]', line.strip()):
                break
                
            article_lines.append(line)
            
    # Son maddeyi kaydet (Madde 86)
    if current_article > 0 and article_lines:
        filename = os.path.join(tsrs1_dir, f"TSRS1_Madde_{current_article}.txt")
        with open(filename, 'w', encoding='utf-8') as out_f:
            out_f.writelines(article_lines)
            
    print(f"Toplam {current_article} madde ayrıştırıldı ve kaydedildi.")

if __name__ == "__main__":
    parse_tsrs1_articles()
