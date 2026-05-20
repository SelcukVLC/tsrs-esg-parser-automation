import os
import re
import pandas as pd

def load_terms():
    terms = {}
    base_dir = "TSRS_Madde_Madde"
    
    # TSRS 1 Terms
    t1_dir = os.path.join(base_dir, "TSRS_1_Ekler", "Ek_A", "Terimler")
    if os.path.exists(t1_dir):
        for f in os.listdir(t1_dir):
            if f.startswith("Terim_") and f.endswith(".txt"):
                term_name = f.replace("Terim_", "").replace(".txt", "").replace("_", " ")
                # Düzeltmeler: Dosya isminden değil, asıl adını okumak daha güvenli ama dosya ismi de yeterli
                with open(os.path.join(t1_dir, f), 'r', encoding='utf-8') as file:
                    first_line = file.readline()
                    if first_line.startswith("TERİM:"):
                        term_name = first_line.replace("TERİM:", "").strip()
                terms[term_name] = "TSRS 1 Sözlük"

    # TSRS 2 Terms
    t2_dir = os.path.join(base_dir, "TSRS_2_Ekler", "Ek_A", "Terimler")
    if os.path.exists(t2_dir):
        for f in os.listdir(t2_dir):
            if f.startswith("Terim_") and f.endswith(".txt"):
                with open(os.path.join(t2_dir, f), 'r', encoding='utf-8') as file:
                    first_line = file.readline()
                    if first_line.startswith("TERİM:"):
                        term_name = first_line.replace("TERİM:", "").strip()
                terms[term_name] = "TSRS 2 Sözlük"
                
    return terms

def find_terms(text, terms_dict):
    found = []
    text_lower = text.lower()
    
    for term, source in terms_dict.items():
        # Bazı terimlerde parantez içi açıklamalar var (örn: Asli kullanıcılar)
        clean_term = term.split("(")[0].strip() 
        clean_term_lower = clean_term.lower()
        
        # Regex ile tam kelime araması (kelimenin içinde geçenleri yakalamamak için)
        # Türkçe karakter duyarlılığı nedeniyle \b yerine daha güvenli bir yöntem:
        # Basitçe in operatörü kullanıp, çok genel kelimeleri filtreleyebiliriz.
        # Ancak mevzuat terimleri spesifik olduğu için 'in' operatörü genelde güvenlidir.
        if clean_term_lower in text_lower:
            found.append(term)
            
    return " | ".join(found) if found else ""

def find_references(text):
    # (Bkz. B13 - B33 paragrafları), (Bkz. Ek A), Bkz. Ek B, vb.
    refs = []
    
    # 1. Paragraf Atıfları: B1-B12, B3, C4 vb.
    para_pattern = re.compile(r'([A-E]\d+(?:\s*-\s*[A-E]\d+)?\s*paragraf[a-zı]*)', re.IGNORECASE)
    para_matches = para_pattern.findall(text)
    for m in para_matches:
        refs.append(m.strip())
        
    # 2. Ek Atıfları: Ek A, Ek B
    ek_pattern = re.compile(r'(Ek\s+[A-E])', re.IGNORECASE)
    ek_matches = ek_pattern.findall(text)
    for m in ek_matches:
        # Sadece eşsiz olanları ekle
        if m.upper() not in [r.upper() for r in refs]:
            refs.append(m.upper())
            
    return " | ".join(refs) if refs else ""

def process_excel():
    input_file = "TSRS_Moduler_Egitim_Mevzuati.xlsx"
    output_file = "TSRS_Moduler_Egitim_Mevzuati_Eslestirilmis.xlsx"
    
    terms_dict = load_terms()
    print(f"Toplam {len(terms_dict)} adet Ek A terimi hafızaya alındı.")
    
    xl = pd.ExcelFile(input_file)
    writer = pd.ExcelWriter(output_file, engine='xlsxwriter')
    
    workbook = writer.book
    header_format = workbook.add_format({'bold': True, 'fg_color': '#4F81BD', 'font_color': 'white', 'border': 1})
    main_format = workbook.add_format({'bold': True, 'text_wrap': True, 'valign': 'top', 'fg_color': '#D9E1F2', 'border': 1})
    sub_format = workbook.add_format({'text_wrap': True, 'valign': 'top', 'border': 1})
    
    # Yeni eşleştirme sütunları için özel renk
    match_format_main = workbook.add_format({'bold': True, 'text_wrap': True, 'valign': 'top', 'fg_color': '#E2EFDA', 'border': 1})
    match_format_sub = workbook.add_format({'text_wrap': True, 'valign': 'top', 'fg_color': '#E2EFDA', 'border': 1})

    for sheet_name in xl.sheet_names:
        df = xl.parse(sheet_name)
        
        # Yeni Sütunlar
        df['İlgili Terimler (Ek A)'] = df['Orijinal Mevzuat Metni'].apply(lambda x: find_terms(str(x), terms_dict))
        df['İlgili Rehber Paragrafları (Ekler)'] = df['Orijinal Mevzuat Metni'].apply(lambda x: find_references(str(x)))
        
        df.to_excel(writer, sheet_name=sheet_name[:31], index=False)
        worksheet = writer.sheets[sheet_name[:31]]
        
        # Sütun genişlikleri
        worksheet.set_column('A:A', 12)
        worksheet.set_column('B:B', 20)
        worksheet.set_column('C:C', 80)
        worksheet.set_column('D:E', 30)
        
        columns = ["Standart", "Madde No", "Orijinal Mevzuat Metni", "İlgili Terimler (Ek A)", "İlgili Rehber Paragrafları (Ekler)"]
        for col_num, value in enumerate(columns):
            worksheet.write(0, col_num, value, header_format)
            
        for row_num in range(len(df)):
            row = df.iloc[row_num]
            # Is_Main kontrolünü Madde No'dan yapalım (Eğer içinde parantez yoksa ana maddedir)
            is_main = not bool(re.search(r'\(', str(row['Madde No'])))
            
            fmt_std = main_format if is_main else sub_format
            fmt_match = match_format_main if is_main else match_format_sub
            
            worksheet.write(row_num + 1, 0, row['Standart'], fmt_std)
            worksheet.write(row_num + 1, 1, row['Madde No'], fmt_std)
            worksheet.write(row_num + 1, 2, row['Orijinal Mevzuat Metni'], fmt_std)
            worksheet.write(row_num + 1, 3, row['İlgili Terimler (Ek A)'], fmt_match)
            worksheet.write(row_num + 1, 4, row['İlgili Rehber Paragrafları (Ekler)'], fmt_match)

    writer.close()
    print(f"Eşleştirme tamamlandı ve {output_file} olarak kaydedildi.")

if __name__ == "__main__":
    process_excel()
