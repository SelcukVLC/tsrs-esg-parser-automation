import os
import pandas as pd

def get_tsrs1_module(madde_no):
    if 1 <= madde_no <= 10: return "Modül 1: Genel Çerçeve ve Kapsam"
    elif 11 <= madde_no <= 24: return "Modül 3: Kavramsal Çerçeve"
    elif 25 <= madde_no <= 27: return "Modül 4: Yönetişim"
    elif 28 <= madde_no <= 42: return "Modül 5: Strateji"
    elif 43 <= madde_no <= 44: return "Modül 6: Risk Yönetimi"
    elif 45 <= madde_no <= 53: return "Modül 7: Metrik ve Hedefler"
    elif 54 <= madde_no <= 86: return "Modül 8: Genel Hükümler ve Uygulama"
    return "Tanımsız"

def get_tsrs2_module(madde_no):
    if 1 <= madde_no <= 5: return "Modül 1: Genel Çerçeve ve Kapsam"
    elif 6 <= madde_no <= 7: return "Modül 4: Yönetişim"
    elif 8 <= madde_no <= 22: return "Modül 5: Strateji"
    elif 23 <= madde_no <= 26: return "Modül 6: Risk Yönetimi"
    elif 27 <= madde_no <= 37: return "Modül 7: Metrik ve Hedefler"
    return "Tanımsız"

def build_excel():
    data = []
    
    base_dir = "TSRS_Madde_Madde"
    tsrs1_dir = os.path.join(base_dir, "TSRS_1_Maddeler")
    tsrs2_dir = os.path.join(base_dir, "TSRS_2_Maddeler")
    
    # Process TSRS 1
    if os.path.exists(tsrs1_dir):
        for i in range(1, 87):
            filename = os.path.join(tsrs1_dir, f"TSRS1_Madde_{i}.txt")
            if os.path.exists(filename):
                with open(filename, 'r', encoding='utf-8') as f:
                    content = f.read().strip()
                
                data.append({
                    "Eğitim Modülü": get_tsrs1_module(i),
                    "Standart": "TSRS 1",
                    "Madde No": f"Madde {i}",
                    "Orijinal Mevzuat Metni": content,
                    "Eğitmen Özeti / Notlar": "[Kendi notlarınızı buraya ekleyebilirsiniz]"
                })
                
    # Process TSRS 2
    if os.path.exists(tsrs2_dir):
        for i in range(1, 38):
            filename = os.path.join(tsrs2_dir, f"TSRS2_Madde_{i}.txt")
            if os.path.exists(filename):
                with open(filename, 'r', encoding='utf-8') as f:
                    content = f.read().strip()
                
                data.append({
                    "Eğitim Modülü": get_tsrs2_module(i),
                    "Standart": "TSRS 2",
                    "Madde No": f"Madde {i}",
                    "Orijinal Mevzuat Metni": content,
                    "Eğitmen Özeti / Notlar": "[Kendi notlarınızı buraya ekleyebilirsiniz]"
                })
                
    # Create DataFrame and save
    df = pd.DataFrame(data)
    
    # Sort by Modül, Standart, Madde No
    df['Modül_Sıra'] = df['Eğitim Modülü'].str.extract('Modül (\d+)').astype(float)
    df['Madde_Sıra'] = df['Madde No'].str.extract('Madde (\d+)').astype(float)
    df = df.sort_values(by=['Modül_Sıra', 'Standart', 'Madde_Sıra'])
    df = df.drop(columns=['Modül_Sıra', 'Madde_Sıra'])
    
    output_file = 'TSRS_Tam_Egitim_Indeksi.xlsx'
    writer = pd.ExcelWriter(output_file, engine='xlsxwriter')
    df.to_excel(writer, sheet_name='TSRS_Tum_Maddeler', index=False)
    
    workbook = writer.book
    worksheet = writer.sheets['TSRS_Tum_Maddeler']
    
    header_format = workbook.add_format({'bold': True, 'text_wrap': True, 'valign': 'top', 'fg_color': '#4F81BD', 'font_color': 'white', 'border': 1})
    cell_format = workbook.add_format({'text_wrap': True, 'valign': 'top', 'border': 1})
    
    for col_num, value in enumerate(df.columns.values):
        worksheet.write(0, col_num, value, header_format)
        
    worksheet.set_column('A:A', 25, cell_format) # Eğitim Modülü
    worksheet.set_column('B:C', 12, cell_format) # Standart, Madde No
    worksheet.set_column('D:D', 80, cell_format) # Orijinal Metin
    worksheet.set_column('E:E', 40, cell_format) # Eğitmen Notu
    
    writer.close()
    print(f"{output_file} başarıyla oluşturuldu. Toplam {len(data)} satır işlendi.")

if __name__ == "__main__":
    build_excel()
