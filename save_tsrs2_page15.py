import os

def save_tsrs2_page15():
    out_dir = "TSRS_Madde_Madde/TSRS_2_Ekler/Ek_A/Terimler"
    os.makedirs(out_dir, exist_ok=True)
    
    data = {
        "Terim_Karbon_kredisi.txt": "TERİM: Karbon kredisi\n\nTANIM:\nKarbon kredilendirme programı tarafından ihraç edilen ve sera gazı emisyonlarının azaltımını veya uzaklaştıtmasını temsil eden emisyon birimidir. Elektronik bir kayıt sistemi aracılığıyla karbon kredilerine benzersiz bir seri numarası verilir ve karbon kredileri, bu sistem aracılığıyla ihraç edilir, izlenir ve iptal edilir.\n",
        
        "Terim_Kuresel_isinma_potansiyeli.txt": "TERİM: Küresel ısınma potansiyeli\n\nTANIM:\nBelirli bir sera gazının bir biriminin, bir birim CO2 ile karşılaştırıldığında oluşturduğu ışınımsal zorlama etkisini (atmosfere zarar derecesini) tanımlayan bir faktördür.\n",
        
        "Terim_Sera_gazlari.txt": "TERİM: Sera gazları\n\nTANIM:\nKyoto Protokolü'nde listelenen yedi sera gazıdır: karbondioksit (CO2), metan (CH4), nitröz oksit (N2O), hidroflorokarbonlar (HFC'ler); nitrojen triflorür (NF3); perflorokarbonlar (PFC'ler) ve kükürt hekzaflorür (SF6).\n",
        
        # Diğer Standartlarda tanımlanan terimler
        "Terim_Aciklama_konusu.txt": "TERİM: Açıklama konusu\n\nTANIM:\nBir TSRS'de veya bir SASB Standardında düzenlendiği şekliyle; belirli sektörde yer alan işletmeler tarafından yürütülen faaliyetlere dayanan, sürdürülebilirlikle ilgili belirli bir risk veya fırsattır.\n",
        
        "Terim_Deger_zinciri.txt": "TERİM: Değer zinciri\n\nTANIM:\nRaporlayan işletmenin iş modeliyle ilişkili tüm etkileşimler, kaynaklar ve ilişkiler ile işletmenin içerisinde faaliyet gösterdiği dış çevredir.\n\nDeğer zinciri; işletmenin -tasarım aşamasından teslimata, tüketime ve kullanım ömrünün sonuna kadar- ürün veya hizmetlerini oluşturmak için kullandığı ve bağımlı olduğu etkileşimleri, kaynakları ve ilişkileri kapsar. Değer zinciri; işletme faaliyetlerindeki (örneğin; işletmenin malzeme ve hizmet tedariki, pazarlama ve ürün ve hizmet satışı ve teslimatı gibi dağıtım kanallarında yer alan insan kaynakları ve finansman) ve işletmenin içerisinde faaliyet gösterdiği coğrafi, jeopolitik ve düzenleyici çevrelerdeki etkileşimleri, kaynakları ve ilişkileri de içerir.\n",
        
        "Terim_Genel_amacli_finansal_raporlar.txt": "TERİM: Genel amaçlı finansal raporlar\n\nTANIM:\nRaporlayan işletme hakkında, o işletmeye kaynak sağlamaya ilişkin kararlar verirken asli kullanıcılar için faydalı olacak finansal bilgileri sağlayan raporlardır. Bu kararlar, aşağıdakilere ilişkin kararları içerir:\n(a) Özkaynak araçlarının ve borçlanma araçlarını satın alınması, satılması veya elde tutulması,\n(b) Kredi ve diğer borçlanma araçlarının alınması ya da satılması veya\n(c) İşletme yönetiminin işletmenin ekonomik kaynaklarını kullanmasını etkileyen, yönetimin faaliyetlerini oylama ya da başka bir şekilde etkileme gibi hakların kullanılması.\n\nGenel amaçlı finansal raporlama, -bunlarla sınırlı olmamak üzere- işletmenin genel amaçlı finansal tablolarını ve sürdürülebilirlikle ilgili finansal açıklamalarını içerir.\n",
        
        "Terim_Genel_amacli_finansal_raporlarin_asli_kullanicilari.txt": "TERİM: Genel amaçlı finansal raporların asli kullanıcıları (Asli kullanıcılar)\n\nTANIM:\nMevcut ve potansiyel yatırımcılar, borç verenler ve kredi veren diğer taraflardır.\n",
        
        "Terim_Is_modeli.txt": "TERİM: İş modeli\n\nTANIM:\nİşletmenin stratejik amaçlarını yerine getirmeyi, işletme için değer yaratmayı ve dolayısıyla kısa, orta ve uzun vadede nakit akışı yaratmayı amaçlayan ve girdileri, işletme faaliyetleri aracılığıyla çıktılara ve sonuçlara dönüştüren sistemdir.\n",
        
        "Terim_Mumkun_olmama.txt": "TERİM: Mümkün olmama\n\nTANIM:\nBir hükmü uygulamak, işletme uygulamak için makul her türlü çabayı göstermesine rağmen söz konusu hükmü uygulayamıyorsa, mümkün değildir.\n"
    }

    for filename, content in data.items():
        with open(os.path.join(out_dir, filename), 'w', encoding='utf-8') as f:
            f.write(content)
            
    print("TSRS 2 Page 15 terms saved successfully.")

if __name__ == "__main__":
    save_tsrs2_page15()
