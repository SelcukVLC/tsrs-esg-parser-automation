import os

def save_items():
    out_dir = "TSRS_Madde_Madde/TSRS_1_Ekler/Ek_A/Terimler"
    os.makedirs(out_dir, exist_ok=True)
    
    data = {
        "Terim_Aciklama_Konusu.txt": "TERİM: Açıklama konusu\n\nTANIM:\nBir TSRS'de veya bir SASB Standardında düzenlendiği şekliyle; belirli sektörde yer alan işletmeler tarafından yürütülen faaliyetlere dayanan, sürdürülebilirlikle ilgili belirli bir risk veya fırsattır.\n",
        
        "Terim_Deger_Zinciri.txt": "TERİM: Değer zinciri\n\nTANIM:\nRaporlayan işletmenin iş modeliyle ilişkili tüm etkileşimler, kaynaklar ve ilişkiler ile işletmenin içerisinde faaliyet gösterdiği dış çevredir.\n\nDeğer zinciri; işletmenin -tasarım aşamasından teslimata, tüketime ve kullanım ömrünün sonuna kadar- ürün veya hizmetlerini oluşturmak için kullandığı ve bağımlı olduğu etkileşimleri, kaynakları ve ilişkileri kapsar. Değer zinciri; işletme faaliyetlerindeki (örneğin; işletmenin malzeme ve hizmet tedariki, pazarlama ve ürün ve hizmet satışı ve teslimatı gibi dağıtım kanallarında yer alan insan kaynakları ve finansman) ve işletmenin içerisinde faaliyet gösterdiği coğrafi, jeopolitik ve düzenleyici çevrelerdeki etkileşimleri, kaynakları ve ilişkileri de içerir.\n",
        
        "Terim_Genel_Amacli_Finansal_Raporlar.txt": "TERİM: Genel amaçlı finansal raporlar\n\nTANIM:\nRaporlayan işletme hakkında, o işletmeye kaynak sağlamaya ilişkin kararlar verirken asli kullanıcılar için faydalı olacak finansal bilgileri sağlayan raporlardır. Bu kararlar, aşağıdakilere ilişkin kararları içerir:\n(a) Özkaynak araçlarının ve borçlanma araçlarının satın alınması, satılması veya elde tutulması,\n(b) Kredi ve diğer borçlanma araçlarının alınması ya da satılması veya\n(c) İşletme yönetiminin işletmenin ekonomik kaynaklarını kullanmasını etkileyen, yönetimin faaliyetlerini oylama ya da başka bir şekilde etkileme gibi hakların kullanılması.\n\nGenel amaçlı finansal raporlama, -bunlarla sınırlı olmamak üzere- işletmenin genel amaçlı finansal tablolarını ve sürdürülebilirlikle ilgili finansal açıklamalarını içerir.\n",
        
        "Terim_Genel_Amacli_Finansal_Raporlarin_Asli_Kullanicilari.txt": "TERİM: Genel amaçlı finansal raporların asli kullanıcıları (Asli kullanıcılar)\n\nTANIM:\nMevcut ve potansiyel yatırımcılar, borç verenler ve kredi veren diğer taraflardır.\n",
        
        "Terim_Genel_Amacli_Finansal_Raporlarin_Kullanicilari.txt": "TERİM: Genel amaçlı finansal raporların kullanıcıları (Kullanıcılar)\n\nTANIM:\nBakınız; genel amaçlı finansal raporların asli kullanıcıları (asli kullanıcılar).\n",
        
        "Terim_Is_Modeli.txt": "TERİM: İş modeli\n\nTANIM:\nİşletmenin stratejik amaçlarını yerine getirmeyi, işletme için değer yaratmayı ve dolayısıyla kısa, orta ve uzun vadede nakit akışı yaratmayı amaçlayan ve girdileri, işletme faaliyetleri aracılığıyla çıktılara ve sonuçlara dönüştüren sistemdir.\n",
        
        "Terim_Mumkun_Olmama.txt": "TERİM: Mümkün olmama\n\nTANIM:\nBir hükmü uygulamak, işletme uygulamak için makul her türlü çabayı göstermesine rağmen söz konusu hükmü uygulayamıyorsa, mümkün değildir.\n",
        
        "Terim_Onemli_Bilgi.txt": "TERİM: Önemli bilgi\n\nTANIM:\nSürdürülebilirlikle ilgili finansal açıklamalar bağlamında bilgi; bilgilerin verilmemesinin, yanlış verilmesinin veya gizlenmesinin; genel amaçlı finansal raporların asli kullanıcılarının, finansal tablolar ile sürdürülebilirliğe ilişkin finansal açıklamaları içeren ve belirli bir raporlayan işletme hakkında bilgi sağlayan bu raporlara dayanarak verecekleri kararları etkilemesi makul ölçüde bekleniyorsa önemlidir.\n",
        
        "Terim_Raporlayan_Isletme.txt": "TERİM: Raporlayan işletme\n\nTANIM:\nGenel amaçlı finansal tabloları hazırlamakla yükümlü olan veya bunları hazırlamayı seçen işletmedir.\n",
        
        "Terim_Senaryo_Analizi.txt": "TERİM: Senaryo analizi\n\nTANIM:\nGelecekteki olayların olası sonuçlarının belirsizlik koşullarında belirlenmesi ve değerlendirilmesi sürecidir.\n"
    }

    # Remove the old buggy files
    old_files = [f for f in os.listdir(out_dir) if f.startswith("Terim_")]
    for f in old_files:
        os.remove(os.path.join(out_dir, f))

    for filename, content in data.items():
        with open(os.path.join(out_dir, filename), 'w', encoding='utf-8') as f:
            f.write(content)
            
    print("Page 15 terms saved successfully.")

if __name__ == "__main__":
    save_items()
