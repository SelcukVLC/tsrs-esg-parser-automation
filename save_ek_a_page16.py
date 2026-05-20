import os

def save_items_page16():
    out_dir = "TSRS_Madde_Madde/TSRS_1_Ekler/Ek_A/Terimler"
    
    data = {
        "Terim_Surdurulebilirlikle_Ilgili_Finansal_Aciklamalar.txt": "TERİM: Sürdürülebilirlikle ilgili finansal açıklamalar\n\nTANIM:\nRaporlayan işletmenin kısa, orta veya uzun vadede nakit akışlarını, finansmana erişimini veya sermaye maliyetini etkilemesi makul ölçüde beklenebilecek sürdürülebilirlikle ilgili risklerine ve fırsatlarına ilişkin bilgi sağlayan, genel amaçlı finansal raporların belirli bir biçimidir ve işletmenin yönetişimi, stratejisi ve sürdürülebilirlikle ilgili söz konusu risk ve fırsatlarla ilgili risk yönetimi ve ilgili metrik ve hedeflerle ilgili bilgileri de içerir.\n",
        
        "Terim_Turkiye_Surdurulebilirlik_Raporlama_Standartlari.txt": "TERİM: Türkiye Sürdürülebilirlik Raporlama Standartları\n\nTANIM:\nKamu Gözetimi, Muhasebe ve Denetim Standartları Kurumu tarafından bu adla yayımlanan standartlardır.\n"
    }

    for filename, content in data.items():
        with open(os.path.join(out_dir, filename), 'w', encoding='utf-8') as f:
            f.write(content)
            
    print("Page 16 terms saved successfully.")

if __name__ == "__main__":
    save_items_page16()
