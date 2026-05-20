import os

def save_tsrs2_page14():
    out_dir = "TSRS_Madde_Madde/TSRS_2_Ekler/Ek_A/Terimler"
    os.makedirs(out_dir, exist_ok=True)
    
    data = {
        "Terim_Iklimle_ilgili_gecis_plani.txt": "TERİM: İklimle ilgili geçiş planı\n\nTANIM:\nİşletmenin genel stratejisinin bir boyutudur ve sera gazı emisyonlarını azaltmak gibi eylemler de dâhil olmak üzere, daha düşük karbonlu ekonomiye geçişine yönelik hedeflerini, eylemlerini veya kaynaklarını ortaya koyar.\n",
        
        "Terim_Iklimle_ilgili_gecis_riski.txt": "TERİM: İklimle ilgili geçiş riski\n\nTANIM:\nDüşük karbon ekonomisine geçiş çabalarından kaynaklanan risklerdir. Geçiş riskleri; politika, yasal, teknoloji, pazar ve itibar risklerini içerir. Bu riskler; artan işletme maliyetleri veya iklimle ilgili yeni veya değişen düzenlemeler nedeniyle varlık değer düşüklüğü gibi, işletme için finansal sonuçlar doğurabilir. İşletmenin finansal performansı, değişen tüketici talepleri ve yeni teknolojilerin geliştirilmesinden ve etkin şekilde kullanılmasından da etkilenebilir.\n",
        
        "Terim_Iklimle_ilgili_riskler_ve_firsatlar.txt": "TERİM: İklimle ilgili riskler ve fırsatlar\n\nTANIM:\nİklimle ilgili riskler, iklim değişikliğinin bir işletme üzerindeki potansiyel olumsuz etkilerini ifade eder. Bu riskler, iklimle ilgili fiziksel riskler ve iklimle ilgili geçiş riskleri olarak sınıflandırılır.\n\nİklimle ilgili fırsatlar, bir işletme için iklim değişikliğinden kaynaklanan potansiyel olumlu etkileri ifade eder. İklim değişikliğini hafifletme ve iklim değişikliğine adaptasyon sağlama çabaları, işletme açısından iklimle ilgili fırsatlar doğurabilir.\n",
        
        "Terim_Kapsam_1_sera_gazi_emisyonlari.txt": "TERİM: Kapsam 1 sera gazı emisyonları\n\nTANIM:\nBir işletmenin sahip olduğu veya kontrol ettiği kaynaklardan ortaya çıkan doğrudan sera gazı emisyonlarıdır.\n",
        
        "Terim_Kapsam_2_sera_gazi_emisyonlari.txt": "TERİM: Kapsam 2 sera gazı emisyonları\n\nTANIM:\nİşletme tarafından tüketilen satın alınmış veya edinilmiş elektriğin, buharın, ısıtmanın veya soğutmanın üretiminden kaynaklanan dolaylı sera gazı emisyonlarıdır.\n\nSatın alınmış ve edinilmiş elektrik; işletme tarafından satın alınarak veya başka bir yöntemle işletme sınırlarına kadar getirilen elektriktir. Kapsam 2 sera gazı emisyonları, fiziki olarak, elektriğin üretildiği tesiste ortaya çıkmaktadır.\n",
        
        "Terim_Kapsam_3_sera_gazi_emisyonlari.txt": "TERİM: Kapsam 3 sera gazı emisyonları\n\nTANIM:\nHem yukarı hem de aşağı yönlü emisyonlar dâhil olmak üzere, işletmenin değer zincirinde ortaya çıkan dolaylı sera gazı emisyonlarıdır (Kapsam 2 sera gazı emisyonları dâhil değildir). Kapsam 3 sera gazı emisyonları, Sera Gazı Protokolü Kurumsal Değer Zinciri (Kapsam 3) Muhasebe ve Raporlama Standardındaki (2011) Kapsam 3 kategorilerini içerir.\n",
        
        "Terim_Kapsam_3_kategorileri.txt": "TERİM: Kapsam 3 kategorileri\n\nTANIM:\nKapsam 3 sera gazı emisyonları, Sera Gazı Protokolü Kurumsal Değer Zinciri (Kapsam 3) Muhasebe ve Raporlama Standardında (2011) açıklandığı üzere aşağıdaki 15 kategoriye ayrılmıştır:\n(1) Satın alınan mal ve hizmetler,\n(2) Sermaye malları,\n(3) Kapsam 1 emisyonlarına veya Kapsam 2 emisyonlarına dâhil olmayan yakıt ve enerjiyle ilgili faaliyetler,\n(4) Yukarı yönlü ulaşım ve dağıtım,\n(5) Operasyonlarda üretilen atıklar,\n(6) İş seyahatleri,\n(7) Çalışanların işe gidiş gelişleri,\n(8) Yukarı yönlü kiralanan varlıklar,\n(9) Aşağı yönlü ulaşım ve dağıtım,\n(10) Satılan ürünlerin işlenmesi,\n(11) Satılan ürünlerin kullanımı,\n(12) Satılan ürünlerden kullanım ömrü dolanlara uygulanacak işlem,\n(13) Aşağı yönlü kiralanan varlıklar,\n(14) Bayilikler ve\n(15) Yatırımlar.\n"
    }

    for filename, content in data.items():
        with open(os.path.join(out_dir, filename), 'w', encoding='utf-8') as f:
            f.write(content)
            
    print("TSRS 2 Page 14 terms saved successfully.")

if __name__ == "__main__":
    save_tsrs2_page14()
