import os
import re
import pandas as pd

def get_module(std_name, madde_no):
    if std_name == "TSRS 1":
        if 1 <= madde_no <= 10: return "Modül_1_Genel_Cerceve"
        elif 11 <= madde_no <= 24: return "Modül_3_Kavramsal_Cerceve"
        elif 25 <= madde_no <= 27: return "Modül_4_Yonetisim"
        elif 28 <= madde_no <= 42: return "Modül_5_Strateji"
        elif 43 <= madde_no <= 44: return "Modül_6_Risk_Yonetimi"
        elif 45 <= madde_no <= 53: return "Modül_7_Metrik_Hedefler"
        elif 54 <= madde_no <= 86: return "Modül_8_Genel_Hukumler"
    elif std_name == "TSRS 2":
        if 1 <= madde_no <= 5: return "Modül_1_Genel_Cerceve"
        elif 6 <= madde_no <= 7: return "Modül_4_Yonetisim"
        elif 8 <= madde_no <= 22: return "Modül_5_Strateji"
        elif 23 <= madde_no <= 26: return "Modül_6_Risk_Yonetimi"
        elif 27 <= madde_no <= 37: return "Modül_7_Metrik_Hedefler"
    return "Tanimsiz"

def parse_and_distribute():
    data = []
    base_dir = "TSRS_Madde_Madde"
    standards = [("TSRS 1", "TSRS_1_Maddeler", 86), ("TSRS 2", "TSRS_2_Maddeler", 37)]
    sub_pattern = re.compile(r'^(\([a-z]\)|\([ivx]+\)|\(\d+\))\s*(.*)')
    
    for std_name, folder_name, max_articles in standards:
        std_dir = os.path.join(base_dir, folder_name)
        if not os.path.exists(std_dir): continue
            
        for i in range(1, max_articles + 1):
            filename = os.path.join(std_dir, f"{std_name.replace(' ', '')}_Madde_{i}.txt")
            if not os.path.exists(filename): continue
                
            module_name = get_module(std_name, i)
            
            with open(filename, 'r', encoding='utf-8') as f:
                lines = f.readlines()
                
            main_article_text = ""
            current_sub = ""
            current_sub_text = []
            is_main = True
            
            for line in lines:
                if not line.strip(): continue
                
                if is_main:
                    match_sub = sub_pattern.match(line.strip())
                    if match_sub:
                        is_main = False
                        current_sub = match_sub.group(1)
                        current_sub_text = [match_sub.group(2)]
                    else:
                        main_article_text += line
                else:
                    match_sub = sub_pattern.match(line.strip())
                    if match_sub:
                        data.append({
                            "Modül": module_name,
                            "Standart": std_name,
                            "Madde_Sira": i,
                            "Madde No": f"Madde {i} {current_sub}",
                            "Orijinal Mevzuat Metni": " ".join(current_sub_text).strip(),
                            "Is_Main": False
                        })
                        current_sub = match_sub.group(1)
                        current_sub_text = [match_sub.group(2)]
                    else:
                        current_sub_text.append(line.strip())
            
            # Ana maddeyi kaydet
            data.append({
                "Modül": module_name,
                "Standart": std_name,
                "Madde_Sira": i,
                "Madde No": f"Madde {i}",
                "Orijinal Mevzuat Metni": main_article_text.strip(),
                "Is_Main": True
            })
            
            # Son kalan alt maddeyi kaydet
            if current_sub_text and not is_main:
                data.append({
                    "Modül": module_name,
                    "Standart": std_name,
                    "Madde_Sira": i,
                    "Madde No": f"Madde {i} {current_sub}",
                    "Orijinal Mevzuat Metni": " ".join(current_sub_text).strip(),
                    "Is_Main": False
                })

    df = pd.DataFrame(data)
    
    # Is_Main olanları başa al
    df['Sub_Index'] = df.groupby(['Standart', 'Madde_Sira']).cumcount()
    df.loc[df['Is_Main'] == True, 'Sub_Index'] = -1
    df = df.sort_values(by=['Modül', 'Standart', 'Madde_Sira', 'Sub_Index'])
    
    output_file = 'TSRS_Moduler_Egitim_Mevzuati.xlsx'
    writer = pd.ExcelWriter(output_file, engine='xlsxwriter')
    
    workbook = writer.book
    header_format = workbook.add_format({'bold': True, 'fg_color': '#4F81BD', 'font_color': 'white', 'border': 1})
    main_format = workbook.add_format({'bold': True, 'text_wrap': True, 'valign': 'top', 'fg_color': '#D9E1F2', 'border': 1})
    sub_format = workbook.add_format({'text_wrap': True, 'valign': 'top', 'border': 1})
    
    # Modülleri benzersiz al ve sırala
    modules = sorted(df['Modül'].unique())
    
    for mod in modules:
        mod_df = df[df['Modül'] == mod]
        worksheet = workbook.add_worksheet(mod[:31]) # Excel sheet name limit is 31 chars
        
        worksheet.set_column('A:A', 12)
        worksheet.set_column('B:B', 20)
        worksheet.set_column('C:C', 100)
        
        columns = ["Standart", "Madde No", "Orijinal Mevzuat Metni"]
        for col_num, value in enumerate(columns):
            worksheet.write(0, col_num, value, header_format)
            
        for row_num in range(len(mod_df)):
            row = mod_df.iloc[row_num]
            fmt = main_format if row['Is_Main'] else sub_format
            worksheet.write(row_num + 1, 0, row['Standart'], fmt)
            worksheet.write(row_num + 1, 1, row['Madde No'], fmt)
            worksheet.write(row_num + 1, 2, row['Orijinal Mevzuat Metni'], fmt)
            
    writer.close()
    print(f"{output_file} başarıyla oluşturuldu. Toplam {len(modules)} modül sayfasına bölündü.")

if __name__ == "__main__":
    parse_and_distribute()
