import fitz

def test_blocks():
    doc = fitz.open("../TSRS 1.pdf")
    page = doc[14] # Sayfa 15 (0-indexli)
    blocks = page.get_text("blocks")
    
    # blocks format: (x0, y0, x1, y1, "text", block_no, block_type)
    for b in blocks:
        if b[6] == 0: # Sadece metin blokları
            print(f"X: {b[0]:.1f}, Y: {b[1]:.1f} | Text: {b[4][:30].strip()}...")
            
if __name__ == "__main__":
    test_blocks()
