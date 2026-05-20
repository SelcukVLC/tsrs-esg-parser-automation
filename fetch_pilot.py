import pandas as pd

def fetch_pilot_data():
    df = pd.read_excel("TSRS_Alt_Maddeli_Renkli_Mevzuat.xlsx", sheet_name="Sirali_Mevzuat")
    
    # Sadece TSRS 1'i ve "Madde X" formatında X <= 15 olanları alalım
    pilot_rows = []
    
    for idx, row in df.iterrows():
        if row['Standart'] != 'TSRS 1': continue
        
        madde_str = str(row['Madde No'])
        # "Madde 1", "Madde 1 (a)" vb.
        # Numarayı çıkaralım
        parts = madde_str.split(' ')
        if len(parts) >= 2 and parts[0] == 'Madde':
            try:
                m_no = int(parts[1])
                if m_no <= 15:
                    pilot_rows.append({
                        "Madde No": madde_str,
                        "Metin": str(row['Orijinal Mevzuat Metni'])
                    })
                elif m_no > 15:
                    break # Sıralı olduğu için 16'ya gelince durabiliriz
            except ValueError:
                pass
                
    for i, r in enumerate(pilot_rows):
        print(f"--- {r['Madde No']} ---")
        print(f"{r['Metin'][:500]}...") # Print first 500 chars to avoid overwhelming the context window
        print()

if __name__ == "__main__":
    fetch_pilot_data()
