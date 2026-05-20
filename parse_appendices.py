import os
import re

def parse_appendices():
    standards = [
        {"name": "TSRS_1", "file": "TSRS_1_CLEAN.txt"},
        {"name": "TSRS_2", "file": "TSRS_2_CLEAN.txt"}
    ]
    
    base_dir = "TSRS_Madde_Madde"
    
    for std in standards:
        std_name = std["name"]
        file_path = std["file"]
        
        if not os.path.exists(file_path):
            print(f"File not found: {file_path}")
            continue
            
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            
        ekler_dir = os.path.join(base_dir, f"{std_name}_Ekler")
        os.makedirs(ekler_dir, exist_ok=True)
        
        current_ek_letter = None
        current_ek_dir = None
        
        # Ek A için
        ek_a_lines = []
        
        # Diğer ekler için (B, C, vb.)
        current_article = None
        article_lines = []
        intro_lines = [] # Ek başlığı ve ilk maddeye kadarki açıklama metinleri
        
        inside_appendices = False
        
        for line in lines:
            # Ek başlangıcı tespiti
            ek_match = re.match(r'^Ek ([A-Z])\s*$', line.strip())
            
            if ek_match:
                # Eğer daha önce bir ekin içindeysek, onu kaydedelim
                if current_ek_letter == 'A':
                    with open(os.path.join(current_ek_dir, "Ek_A_Tum.txt"), 'w', encoding='utf-8') as out_f:
                        out_f.writelines(ek_a_lines)
                elif current_ek_letter: # B, C, D vb.
                    # Son açık olan maddeyi kaydet
                    if current_article and article_lines:
                        with open(os.path.join(current_ek_dir, f"{current_article}.txt"), 'w', encoding='utf-8') as out_f:
                            out_f.writelines(article_lines)
                    # Eğer intro metni varsa kaydet (Giris.txt)
                    if intro_lines:
                        with open(os.path.join(current_ek_dir, "Giris.txt"), 'w', encoding='utf-8') as out_f:
                            out_f.writelines(intro_lines)
                            
                # Yeni Eke geçiş
                inside_appendices = True
                current_ek_letter = ek_match.group(1)
                current_ek_dir = os.path.join(ekler_dir, f"Ek_{current_ek_letter}")
                os.makedirs(current_ek_dir, exist_ok=True)
                
                print(f"{std_name} - Ek {current_ek_letter} bulundu.")
                
                # Değişkenleri sıfırla
                ek_a_lines = [line]
                current_article = None
                article_lines = []
                intro_lines = [line]
                continue
                
            if not inside_appendices:
                continue
                
            if current_ek_letter == 'A':
                ek_a_lines.append(line)
            else:
                # Ek B, C, D vb. içindeki numaralı paragrafların tespiti (Örn: "B1 ", "C12 ")
                # Harf ve ardışık rakamlar ile boşluk
                article_match = re.match(rf'^({current_ek_letter}\d+)\s+', line)
                
                if article_match:
                    # Önceki maddeyi kaydet
                    if current_article and article_lines:
                        with open(os.path.join(current_ek_dir, f"{current_article}.txt"), 'w', encoding='utf-8') as out_f:
                            out_f.writelines(article_lines)
                    
                    # Yeni maddeye başla
                    current_article = article_match.group(1)
                    article_lines = [line]
                else:
                    # Eğer henüz bir numaralı madde (Örn B1) başlamadıysa, bu satır giris (intro) kısmına aittir
                    if current_article is None:
                        intro_lines.append(line)
                    else:
                        # Maddenin içine ekle
                        article_lines.append(line)
                        
        # Dosya bittiğinde, açık kalan son eki kaydet
        if inside_appendices:
            if current_ek_letter == 'A':
                with open(os.path.join(current_ek_dir, "Ek_A_Tum.txt"), 'w', encoding='utf-8') as out_f:
                    out_f.writelines(ek_a_lines)
            elif current_ek_letter:
                if current_article and article_lines:
                    with open(os.path.join(current_ek_dir, f"{current_article}.txt"), 'w', encoding='utf-8') as out_f:
                        out_f.writelines(article_lines)
                if intro_lines:
                    with open(os.path.join(current_ek_dir, "Giris.txt"), 'w', encoding='utf-8') as out_f:
                        out_f.writelines(intro_lines)
                        
        print(f"{std_name} ekleri ayrıştırıldı.")

if __name__ == "__main__":
    parse_appendices()
