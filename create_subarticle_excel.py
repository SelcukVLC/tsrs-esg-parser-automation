import os
import re
import pandas as pd

def parse_into_subarticles():
    data = []
    
    base_dir = "TSRS_Madde_Madde"
    standards = [("TSRS 1", "TSRS_1_Maddeler", 86), ("TSRS 2", "TSRS_2_Maddeler", 37)]
    
    for std_name, folder_name, max_articles in standards:
        std_dir = os.path.join(base_dir, folder_name)
        if not os.path.exists(std_dir): continue
            
        for i in range(1, max_articles + 1):
            filename = os.path.join(std_dir, f"{std_name.replace(' ', '')}_Madde_{i}.txt")
            if not os.path.exists(filename): continue
                
            with open(filename, 'r', encoding='utf-8') as f:
                lines = f.readlines()
                
            # İlk satır her zaman ana maddedir
            main_article_text = ""
            current_sub = ""
            current_sub_text = []
            
            # Alt bentleri yakalamak için Regex
            # (a), (b) gibi veya (i), (ii) gibi veya (1), (2) gibi
            sub_pattern = re.compile(r'^(\([a-z]\)|\([ivx]+\)|\(\d+\))\s*(.*)')
            
            is_main = True
            for line in lines:
                if not line.strip(): continue
                
                # Eğer ilk kelimede bir sayı varsa (Örn: "27 Yönetişime ilişkin...") bunu ilk madde olarak alalım
                if is_main:
                    match_sub = sub_pattern.match(line.strip())
                    if match_sub:
                        # Ana madde bitti, alt madde başladı
                        is_main = False
                        current_sub = match_sub.group(1)
                        current_sub_text = [match_sub.group(2)]
                    else:
                        main_article_text += line
                else:
                    match_sub = sub_pattern.match(line.strip())
                    if match_sub:
                        # Önceki alt maddeyi kaydet
                        data.append({
                            "Standart": std_name,
                            "Madde_Sira": i,
                            "Madde No": f"Madde {i} {current_sub}",
                            "Orijinal Mevzuat Metni": " ".join(current_sub_text).strip(),
                            "Is_Main": False
                        })
                        # Yeni alt maddeye geç
                        current_sub = match_sub.group(1)
                        current_sub_text = [match_sub.group(2)]
                    else:
                        current_sub_text.append(line.strip())
            
            # Döngü bitince son kalanları kaydet
            # Ana maddeyi en başa ekle (Is_Main=True ile)
            data.append({
                "Standart": std_name,
                "Madde_Sira": i,
                "Madde No": f"Madde {i}",
                "Orijinal Mevzuat Metni": main_article_text.strip(),
                "Is_Main": True
            })
            
            if current_sub_text and not is_main:
                data.append({
                    "Standart": std_name,
                    "Madde_Sira": i,
                    "Madde No": f"Madde {i} {current_sub}",
                    "Orijinal Mevzuat Metni": " ".join(current_sub_text).strip(),
                    "Is_Main": False
                })

    df = pd.DataFrame(data)
    
    # Is_Main=True olanlar üstte, sonrasında diğerleri gelsin
    df['Sub_Index'] = df.groupby(['Standart', 'Madde_Sira']).cumcount()
    # Aslında veriyi eklerken Ana Madde en sona eklendi kodda. Onu sıralamada en başa almak için:
    df.loc[df['Is_Main'] == True, 'Sub_Index'] = -1
    
    df = df.sort_values(by=['Standart', 'Madde_Sira', 'Sub_Index'])
    
    output_file = 'TSRS_Alt_Maddeli_Renkli_Mevzuat.xlsx'
    writer = pd.ExcelWriter(output_file, engine='xlsxwriter')
    df.to_excel(writer, sheet_name='Sirali_Mevzuat', index=False, columns=["Standart", "Madde No", "Orijinal Mevzuat Metni"])
    
    workbook = writer.book
    worksheet = writer.sheets['Sirali_Mevzuat']
    
    header_format = workbook.add_format({'bold': True, 'fg_color': '#4F81BD', 'font_color': 'white', 'border': 1})
    
    # Ana madde (Renkli)
    main_format = workbook.add_format({'bold': True, 'text_wrap': True, 'valign': 'top', 'fg_color': '#D9E1F2', 'border': 1})
    
    # Alt madde (Düz)
    sub_format = workbook.add_format({'text_wrap': True, 'valign': 'top', 'border': 1})
    
    worksheet.set_column('A:A', 12)
    worksheet.set_column('B:B', 20)
    worksheet.set_column('C:C', 100)
    
    for col_num, value in enumerate(["Standart", "Madde No", "Orijinal Mevzuat Metni"]):
        worksheet.write(0, col_num, value, header_format)
        
    # Satır satır renk formatı uygula
    for row_num in range(len(df)):
        is_main = df.iloc[row_num]['Is_Main']
        fmt = main_format if is_main else sub_format
        
        worksheet.write(row_num + 1, 0, df.iloc[row_num]['Standart'], fmt)
        worksheet.write(row_num + 1, 1, df.iloc[row_num]['Madde No'], fmt)
        worksheet.write(row_num + 1, 2, df.iloc[row_num]['Orijinal Mevzuat Metni'], fmt)
        
    writer.close()
    print(f"{output_file} başarıyla oluşturuldu. Toplam {len(data)} satır (alt maddeler dahil) işlendi.")

if __name__ == "__main__":
    parse_into_subarticles()
