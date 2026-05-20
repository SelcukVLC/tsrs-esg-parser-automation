import os
import pandas as pd

def build_sequential_excel():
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
                    "Standart": "TSRS 1",
                    "Madde No": f"Madde {i}",
                    "Orijinal Mevzuat Metni": content,
                    "Madde_Sira_Gizli": i # Sırlama için gizli kolon
                })
                
    # Process TSRS 2
    if os.path.exists(tsrs2_dir):
        for i in range(1, 38):
            filename = os.path.join(tsrs2_dir, f"TSRS2_Madde_{i}.txt")
            if os.path.exists(filename):
                with open(filename, 'r', encoding='utf-8') as f:
                    content = f.read().strip()
                
                data.append({
                    "Standart": "TSRS 2",
                    "Madde No": f"Madde {i}",
                    "Orijinal Mevzuat Metni": content,
                    "Madde_Sira_Gizli": i # Sırlama için gizli kolon
                })
                
    # Create DataFrame and save
    df = pd.DataFrame(data)
    
    # Sort by Standart, Madde No
    df = df.sort_values(by=['Standart', 'Madde_Sira_Gizli'])
    df = df.drop(columns=['Madde_Sira_Gizli']) # Gizli kolonu sil
    
    output_file = 'TSRS_Tip1_Sirali_Mevzuat.xlsx'
    writer = pd.ExcelWriter(output_file, engine='xlsxwriter')
    df.to_excel(writer, sheet_name='Sirali_Mevzuat', index=False)
    
    workbook = writer.book
    worksheet = writer.sheets['Sirali_Mevzuat']
    
    # Başlık ve hücre formatları (Okuması kolay ve organize)
    header_format = workbook.add_format({'bold': True, 'text_wrap': True, 'valign': 'vcenter', 'align': 'center', 'fg_color': '#4F81BD', 'font_color': 'white', 'border': 1})
    cell_format_center = workbook.add_format({'valign': 'top', 'align': 'center', 'border': 1})
    cell_format_text = workbook.add_format({'text_wrap': True, 'valign': 'top', 'border': 1})
    
    for col_num, value in enumerate(df.columns.values):
        worksheet.write(0, col_num, value, header_format)
        
    worksheet.set_column('A:A', 15, cell_format_center) # Standart
    worksheet.set_column('B:B', 15, cell_format_center) # Madde No
    worksheet.set_column('C:C', 110, cell_format_text)  # Orijinal Metin (Çok daha geniş)
    
    writer.close()
    print(f"{output_file} başarıyla oluşturuldu. Toplam {len(data)} satır işlendi.")

if __name__ == "__main__":
    build_sequential_excel()
