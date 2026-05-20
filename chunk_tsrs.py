import re

def chunk_file():
    with open('TSRS_1_RAW.txt', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    # We will use simple string matching to find the start of sections
    # based on the known structure of TSRS 1.
    sections = {
        "Modul1_Genel_Cerceve_Kapsam": ["Amaç", "Kapsam", "Kavramsal temeller"],
        "Modul3_Kavramsal_Cerceve": ["Kavramsal temeller", "Temel içerik"],
        "Modul4_Yonetisim": ["Yönetişim\n", "Strateji\n"],
        "Modul5_Strateji": ["Strateji\n", "Risk yönetimi\n"],
        "Modul6_Risk_Yonetimi": ["Risk yönetimi\n", "Metrikler ve hedefler\n"],
        "Modul7_Metrikler_Hedefler": ["Metrikler ve hedefler\n", "Genel hükümler \n"],
        "Modul8_Uygulama_Esaslari": ["Ek B \nUygulama rehberi", "Ek C"]
    }
    
    # Just save the whole file content into memory
    content = "".join(lines)
    
    # For a safer approach, since the text has page breaks like "--- SAYFA X ---", 
    # it's better to clean those up first.
    clean_content = re.sub(r'\n--- SAYFA \d+ ---\n\n\s*\d+\s*\n', '\n', content)
    clean_content = re.sub(r'\n--- SAYFA \d+ ---\n', '\n', clean_content)
    
    # Let's save the cleaned content so we can see it clearly
    with open('TSRS_1_CLEAN.txt', 'w', encoding='utf-8') as f:
        f.write(clean_content)

chunk_file()
