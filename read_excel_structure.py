import pandas as pd

def inspect_excel():
    file_path = "TSRS_Alt_Maddeli_Renkli_Mevzuat.xlsx"
    
    # Read sheet names
    xl = pd.ExcelFile(file_path)
    print("Sheet Names:", xl.sheet_names)
    
    for sheet in xl.sheet_names:
        print(f"\n--- Sheet: {sheet} ---")
        df = xl.parse(sheet, nrows=5) # read first 5 rows
        print("Columns:", list(df.columns))
        print("First 2 rows:")
        print(df.head(2).to_string(index=False))

if __name__ == "__main__":
    inspect_excel()
