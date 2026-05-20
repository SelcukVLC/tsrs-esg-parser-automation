import os
import fitz  # PyMuPDF
import re

def extract_appendix_images():
    pdfs = {
        "TSRS_1": "../TSRS 1.pdf",
        "TSRS_2": "../TSRS_2.pdf"
    }
    
    out_dir = "TSRS_Ek_Goruntuleri"
    os.makedirs(out_dir, exist_ok=True)
    
    for name, path in pdfs.items():
        if not os.path.exists(path):
            print(f"Hata: {path} bulunamadı.")
            continue
            
        print(f"{name} işleniyor...")
        doc = fitz.open(path)
        
        appendix_start_page = -1
        
        # Ek A'nın nerede başladığını bul
        for i in range(len(doc)):
            page = doc[i]
            text = page.get_text("text")
            
            # "Ek A" genelde sayfanın başında veya belirgin bir yerinde olur
            if re.search(r'(?im)^Ek A\s*$', text) or re.search(r'(?im)^Ek A\s+Tanımlanan', text) or "Ek A\nTanımlanan" in text:
                appendix_start_page = i
                break
                
        if appendix_start_page == -1:
            # Alternatif arama
            for i in range(len(doc)):
                page = doc[i]
                text = page.get_text("text")
                if "Ek A" in text and "Tanımlanan" in text:
                    appendix_start_page = i
                    break
        
        if appendix_start_page != -1:
            print(f"{name} için Ekler {appendix_start_page + 1}. sayfada başlıyor.")
            # Eklerin başladığı sayfadan dosyanın sonuna kadar olan sayfaları resim olarak kaydet
            for i in range(appendix_start_page, len(doc)):
                page = doc[i]
                # Yüksek çözünürlük için matrisi ayarla (DPI 300 civarı için zoom 3x3)
                zoom = 3.0
                mat = fitz.Matrix(zoom, zoom)
                pix = page.get_pixmap(matrix=mat, alpha=False)
                
                img_path = os.path.join(out_dir, f"{name}_Sayfa_{i + 1}.png")
                pix.save(img_path)
                print(f"Kaydedildi: {img_path}")
        else:
            print(f"{name} içerisinde Ek A bulunamadı!")
            
        doc.close()
        
if __name__ == "__main__":
    extract_appendix_images()
