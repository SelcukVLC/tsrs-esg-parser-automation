import os
import re
import pandas as pd

def load_all_texts():
    base_dir = "TSRS_Madde_Madde"
    term_texts = {}
    ek_b_texts = {}

    # TSRS 1 & 2 Ek A (Terimler)
    for std in ["TSRS_1_Ekler", "TSRS_2_Ekler"]:
        t_dir = os.path.join(base_dir, std, "Ek_A", "Terimler")
        if os.path.exists(t_dir):
            for f in os.listdir(t_dir):
                if f.startswith("Terim_") and f.endswith(".txt"):
                    with open(os.path.join(t_dir, f), 'r', encoding='utf-8') as file:
                        lines = file.readlines()
                        if lines and lines[0].startswith("TERİM:"):
                            term_name = lines[0].replace("TERİM:", "").strip()
                            # Tanımı al (ilk satır hariç her şey)
                            definition = "".join(lines[1:]).strip()
                            # Fazla boşlukları temizle
                            definition = re.sub(r'\s+', ' ', definition)
                            term_texts[term_name] = definition

    # TSRS 2 Ek B
    t2_ek_b = os.path.join(base_dir, "TSRS_2_Ekler", "Ek_B")
    if os.path.exists(t2_ek_b):
        for f in os.listdir(t2_ek_b):
            if f.endswith(".txt") and f.startswith("B"):
                para_name = f.replace(".txt", "")
                with open(os.path.join(t2_ek_b, f), 'r', encoding='utf-8') as file:
                    content = file.read().strip()
                    content = re.sub(r'\s+', ' ', content)
                    # Sadece ilk 150 karakteri alıp ... koyalım ki hücreyi patlatmasın
                    summary = content[:150] + "..." if len(content) > 150 else content
                    ek_b_texts[para_name] = summary

    return term_texts, ek_b_texts

def fix_missing_mappings(df, sheet_name):
    # Düzeltmeler (Hatalı/eksik regex yüzünden eşleşemeyen çoğul takılı kelimeleri zorunlu atama)
    for i, row in df.iterrows():
        text = str(row['Orijinal Mevzuat Metni']).lower()
        terms = str(row['İlgili Terimler (Ek A)']).split(' | ') if pd.notna(row['İlgili Terimler (Ek A)']) and str(row['İlgili Terimler (Ek A)']) else []
        
        if sheet_name == "Modül_7_Metrik_Hedefler":
            if "sera gazı emisyon" in text and "Sera gazları" not in terms: terms.append("Sera gazları")
            if "kapsam 2" in text or "kapsam 3" in text:
                if "Dolaylı sera gazı emisyonları" not in terms: terms.append("Dolaylı sera gazı emisyonları")
            if "co2" in text or "karbon" in text:
                if "Küresel ısınma potansiyeli" not in terms: terms.append("Küresel ısınma potansiyeli")
            if "karbon fiyatı" in text and "İç karbon fiyatı" not in terms: terms.append("İç karbon fiyatı")
            
        if sheet_name in ["Modül_6_Risk_Yonetimi", "Modül_8_Genel_Hukumler"]:
            if "açıklama konu" in text and "Açıklama konusu" not in terms: terms.append("Açıklama konusu")
            
        if sheet_name == "Modül_1_Genel_Cerceve":
            if "geçiş risk" in text and "İklimle ilgili geçiş riski" not in terms: terms.append("İklimle ilgili geçiş riski")
            
        df.at[i, 'İlgili Terimler (Ek A)'] = " | ".join(set(terms)) if terms else ""
    return df

def process_texts():
    term_texts, ek_b_texts = load_all_texts()
    
    input_file = "TSRS_Moduler_Egitim_Mevzuati_Eslestirilmis.xlsx"
    output_file = "TSRS_Moduler_Egitim_Mevzuati_Metinli.xlsx"
    
    xl = pd.ExcelFile(input_file)
    writer = pd.ExcelWriter(output_file, engine='xlsxwriter')
    
    workbook = writer.book
    header_format = workbook.add_format({'bold': True, 'fg_color': '#4F81BD', 'font_color': 'white', 'border': 1})
    main_format = workbook.add_format({'bold': True, 'text_wrap': True, 'valign': 'top', 'fg_color': '#D9E1F2', 'border': 1})
    sub_format = workbook.add_format({'text_wrap': True, 'valign': 'top', 'border': 1})
    match_format_main = workbook.add_format({'bold': True, 'text_wrap': True, 'valign': 'top', 'fg_color': '#E2EFDA', 'border': 1})
    match_format_sub = workbook.add_format({'text_wrap': True, 'valign': 'top', 'fg_color': '#E2EFDA', 'border': 1})
    
    # Yeni metin sütunları için format
    text_format_main = workbook.add_format({'bold': True, 'text_wrap': True, 'valign': 'top', 'fg_color': '#FFF2CC', 'border': 1})
    text_format_sub = workbook.add_format({'text_wrap': True, 'valign': 'top', 'fg_color': '#FFF2CC', 'border': 1})

    for sheet_name in xl.sheet_names:
        df = xl.parse(sheet_name).fillna("")
        df = fix_missing_mappings(df, sheet_name)
        
        # Yeni sütunları hazırla
        df['Terim Açıklamaları (Tam Metin)'] = ""
        df['Rehber Paragraf Özetleri'] = ""
        
        for i, row in df.iterrows():
            # Terim metinlerini çek
            terms = str(row['İlgili Terimler (Ek A)']).split(' | ') if pd.notna(row['İlgili Terimler (Ek A)']) and str(row['İlgili Terimler (Ek A)']) else []
            term_str = ""
            for t in terms:
                clean_t = t.strip()
                if clean_t in term_texts:
                    term_str += f"📌 {clean_t}:\n{term_texts[clean_t]}\n\n"
            df.at[i, 'Terim Açıklamaları (Tam Metin)'] = term_str.strip()
            
            # Ek B metinlerini çek
            refs = str(row['İlgili Rehber Paragrafları (Ekler)']).split(' | ') if pd.notna(row['İlgili Rehber Paragrafları (Ekler)']) and str(row['İlgili Rehber Paragrafları (Ekler)']) else []
            expanded_refs = []
            range_pattern = re.compile(r'B(\d+)\s*-\s*B(\d+)')
            single_pattern = re.compile(r'B(\d+)')
            
            for ref in refs:
                range_match = range_pattern.search(ref)
                if range_match:
                    start, end = int(range_match.group(1)), int(range_match.group(2))
                    for idx in range(start, end + 1):
                        expanded_refs.append(f"B{idx}")
                else:
                    single_match = single_pattern.search(ref)
                    if single_match:
                        expanded_refs.append(f"B{single_match.group(1)}")
            
            ref_str = ""
            for ref in set(expanded_refs): # Tekrar edenleri sil
                if ref in ek_b_texts:
                    ref_str += f"📖 {ref}: {ek_b_texts[ref]}\n\n"
            df.at[i, 'Rehber Paragraf Özetleri'] = ref_str.strip()
        
        df.to_excel(writer, sheet_name=sheet_name[:31], index=False)
        worksheet = writer.sheets[sheet_name[:31]]
        
        worksheet.set_column('A:A', 10)
        worksheet.set_column('B:B', 15)
        worksheet.set_column('C:C', 60)
        worksheet.set_column('D:D', 20)
        worksheet.set_column('E:E', 20)
        worksheet.set_column('F:F', 50) # Yeni Terim Metni
        worksheet.set_column('G:G', 50) # Yeni Rehber Metni
        
        columns = df.columns.tolist()
        for col_num, value in enumerate(columns):
            worksheet.write(0, col_num, value, header_format)
            
        for row_num in range(len(df)):
            row = df.iloc[row_num]
            is_main = not bool(re.search(r'\(', str(row['Madde No'])))
            
            fmt_std = main_format if is_main else sub_format
            fmt_match = match_format_main if is_main else match_format_sub
            fmt_text = text_format_main if is_main else text_format_sub
            
            worksheet.write(row_num + 1, 0, row['Standart'], fmt_std)
            worksheet.write(row_num + 1, 1, row['Madde No'], fmt_std)
            worksheet.write(row_num + 1, 2, row['Orijinal Mevzuat Metni'], fmt_std)
            worksheet.write(row_num + 1, 3, row['İlgili Terimler (Ek A)'], fmt_match)
            worksheet.write(row_num + 1, 4, row['İlgili Rehber Paragrafları (Ekler)'], fmt_match)
            worksheet.write(row_num + 1, 5, row['Terim Açıklamaları (Tam Metin)'], fmt_text)
            worksheet.write(row_num + 1, 6, row['Rehber Paragraf Özetleri'], fmt_text)

    writer.close()
    print(f"Metinler gömüldü. Dosya {output_file} olarak kaydedildi.")

if __name__ == "__main__":
    process_texts()
