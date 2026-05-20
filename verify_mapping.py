import os
import re
import pandas as pd

def get_all_appendix_files():
    base_dir = "TSRS_Madde_Madde"
    ek_a_terms = set()
    ek_b_paras = set()

    # TSRS 1 Ek A
    t1_dir = os.path.join(base_dir, "TSRS_1_Ekler", "Ek_A", "Terimler")
    if os.path.exists(t1_dir):
        for f in os.listdir(t1_dir):
            if f.startswith("Terim_") and f.endswith(".txt"):
                with open(os.path.join(t1_dir, f), 'r', encoding='utf-8') as file:
                    first_line = file.readline()
                    if first_line.startswith("TERİM:"):
                        term_name = first_line.replace("TERİM:", "").strip()
                        ek_a_terms.add(term_name)

    # TSRS 2 Ek A
    t2_dir = os.path.join(base_dir, "TSRS_2_Ekler", "Ek_A", "Terimler")
    if os.path.exists(t2_dir):
        for f in os.listdir(t2_dir):
            if f.startswith("Terim_") and f.endswith(".txt"):
                with open(os.path.join(t2_dir, f), 'r', encoding='utf-8') as file:
                    first_line = file.readline()
                    if first_line.startswith("TERİM:"):
                        term_name = first_line.replace("TERİM:", "").strip()
                        ek_a_terms.add(term_name)

    # TSRS 2 Ek B
    t2_ek_b = os.path.join(base_dir, "TSRS_2_Ekler", "Ek_B")
    if os.path.exists(t2_ek_b):
        for f in os.listdir(t2_ek_b):
            if f.endswith(".txt") and f.startswith("B"):
                ek_b_paras.add(f.replace(".txt", ""))
                
    # Diğer ekler varsa eklenebilir, şu an en çok TSRS 2 Ek B'yi test etmiştik.
    return ek_a_terms, ek_b_paras

def verify_mapping():
    ek_a_terms, ek_b_paras = get_all_appendix_files()
    
    input_file = "TSRS_Moduler_Egitim_Mevzuati_Metinli.xlsx"
    xl = pd.ExcelFile(input_file)
    
    found_terms = set()
    found_refs = []
    
    for sheet_name in xl.sheet_names:
        df = xl.parse(sheet_name)
        
        # Terimleri topla
        for val in df['İlgili Terimler (Ek A)'].dropna():
            if str(val).strip():
                terms = [t.strip() for t in str(val).split("|")]
                found_terms.update(terms)
                
        # Referansları topla (B1-B12 gibi)
        for val in df['İlgili Rehber Paragrafları (Ekler)'].dropna():
            if str(val).strip():
                refs = [r.strip() for r in str(val).split("|")]
                found_refs.extend(refs)
                
    # Referans aralıklarını (B1-B12) açalım
    expanded_refs = set()
    range_pattern = re.compile(r'B(\d+)\s*-\s*B(\d+)')
    single_pattern = re.compile(r'B(\d+)')
    
    for ref in found_refs:
        range_match = range_pattern.search(ref)
        if range_match:
            start, end = int(range_match.group(1)), int(range_match.group(2))
            for i in range(start, end + 1):
                expanded_refs.add(f"B{i}")
        else:
            single_match = single_pattern.search(ref)
            if single_match:
                expanded_refs.add(f"B{single_match.group(1)}")
                
    # Karşılaştırma
    missing_terms = ek_a_terms - found_terms
    missing_paras = ek_b_paras - expanded_refs
    
    print("--- DOĞRULAMA SONUÇLARI ---")
    print(f"Toplam Ek A Terimi: {len(ek_a_terms)}, Bulunan: {len(found_terms)}")
    if missing_terms:
        print("Açıkta Kalan Terimler:")
        for t in missing_terms: print(f" - {t}")
    else:
        print("Açıkta Kalan Terim YOK! Tüm terimler başarıyla eşleşmiş.")
        
    print(f"\nToplam Ek B Paragrafı: {len(ek_b_paras)}, Bulunan (veya Kapsanan): {len(expanded_refs)}")
    if missing_paras:
        print("Açıkta Kalan Paragraflar:")
        for p in sorted(missing_paras, key=lambda x: int(x[1:])): print(f" - {p}")
    else:
        print("Açıkta Kalan Ek B Paragrafı YOK! Tümü kapsanmış.")

if __name__ == "__main__":
    verify_mapping()
