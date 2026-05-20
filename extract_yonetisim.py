def chunk_yonetisim():
    with open('TSRS_1_CLEAN.txt', 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    # Yönetişim starts at line 176 (index 175), Strateji starts at line 211 (index 210)
    yonetisim_lines = lines[175:210]
    
    with open('TSRS1_04_Yonetisim.txt', 'w', encoding='utf-8') as f:
        f.writelines(yonetisim_lines)
        
    print("Yönetişim TXT oluşturuldu.")

chunk_yonetisim()
