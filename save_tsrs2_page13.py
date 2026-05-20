import os

def save_tsrs2_page13():
    out_dir = "TSRS_Madde_Madde/TSRS_2_Ekler/Ek_A/Terimler"
    os.makedirs(out_dir, exist_ok=True)
    
    data = {
        "Terim_CO2_esdegeri.txt": "TERİM: CO2 eşdeğeri\n\nTANIM:\nHer bir sera gazının küresel ısınma potansiyelini, bir birim karbondioksitin küresel ısınma potansiyeli cinsinden ifade eden evrensel ölçü birimidir. Bu birim, farklı sera gazlarının salınımını (veya salınımından kaçınmayı) ortak bir temele göre değerlendirmek için kullanılır.\n",
        
        "Terim_Dolayli_sera_gazi_emisyonlari.txt": "TERİM: Dolaylı sera gazı emisyonları\n\nTANIM:\nİşletme faaliyetlerinin bir sonucu olan, ancak başka bir işletmenin sahip olduğu veya kontrol ettiği kaynaklarda meydana gelen emisyonlardır.\n",
        
        "Terim_Finanse_edilen_emisyonlar.txt": "TERİM: Finanse edilen emisyonlar\n\nTANIM:\nİşletmenin yatırım yaptığı veya borç verdiği bir kuruluşun ya da tarafın brüt sera gazı emisyonlarının, işletme tarafından yapılan yatırım veya verilen borç ile ilişkilendirilen kısmıdır. Bu emisyonlar, Sera Gazı Protokolü Kurumsal Değer Zinciri (Kapsam 3) Muhasebe ve Raporlama Standardında (2011) tanımlanan Kapsam 3 Kategori 15'in (yatırımlar) bir parçasıdır.\n",
        
        "Terim_Ic_karbon_fiyati.txt": "TERİM: İç karbon fiyatı\n\nTANIM:\nİşletme tarafından; yatırım, üretim ve tüketim modellerindeki değişikliklerin doğuracağı finansal sonuçlar ile potansiyel teknolojik ilerlemenin ve gelecekteki emisyon azaltım maliyetlerinin doğuracağı finansal sonuçları değerlendirmek amacıyla kullanılan fiyattır. İç karbon fiyatları, işletmeler tarafından işle ilgili çok çeşitli uygulamalarda kullanılabilir. İşletmeler tarafından yaygın olarak kullanılan iki tür iç karbon fiyatı bulunmaktadır:\n(a) İşletmenin ücretlendirmediği; ancak risk etkileri, yeni yatırımlar, projelerin net bugünkü değeri ve çeşitli girişimlerin maliyet ve faydaları gibi hususlar üzerindeki ekonomik etkilerini veya ödünleşimleri anlamak için kullanılabilecek teorik bir maliyet veya itibari bir tutar olan gölge fiyattır ve\n(b) Karbon fiyatı olan bir iç vergi veya harçtır ve işletmenin sera gazı emisyonlarına dayalı olarak bir ticari faaliyetine, ürün hattına veya başka bir iş birimine yüklenir (iç vergi ve ücretler, şirket içi transfer fiyatlandırmasına benzemektedir).\n",
        
        "Terim_Iklim_degisikligiyle_ilgili_en_guncel_uluslararasi_anlasma.txt": "TERİM: İklim değişikliğiyle ilgili en güncel uluslararası anlaşma\n\nTANIM:\nİklim değişikliğiyle mücadele için Birleşmiş Milletler İklim Değişikliği Çerçeve Sözleşmesi üyesi devletler tarafından imzalanan anlaşmadır. Anlaşmalar, sera gazı emisyonlarının azaltımı için normlar ve hedefler belirler.\n",
        
        "Terim_Iklim_direncliligi.txt": "TERİM: İklim dirençliliği\n\nTANIM:\nİşletmenin, iklimle ilgili değişikliklere, gelişmelere veya belirsizliklere uyum sağlama kapasitesidir. İklim dirençliliği, iklimle ilgili geçiş risklerine ve iklimle ilgili fiziksel risklere karşılık verme ve bunlara adaptasyon sağlama yeteneği de dâhil olmak üzere, iklimle ilgili riskleri yönetme ve iklimle ilgili fırsatlardan yararlanma kapasitesini içerir. Bir işletmenin iklim dirençliliği; iklimle ilgili değişiklik, gelişme ve belirsizliklere karşı hem stratejik dirençliliğini hem de operasyonel dirençliliğini içerir.\n",
        
        "Terim_Iklimle_ilgili_fiziksel_riskler.txt": "TERİM: İklimle ilgili fiziksel riskler\n\nTANIM:\nOlay tabanlı gerçekleşen bir iklim değişikliğinden (akut fiziksel risk) veya iklim olaylarındaki uzun vadeli değişimlerden (kronik fiziksel risk) kaynaklanan risklerdir. Akut fiziksel riskler; şiddeti ve sıklığı artan fırtınalar, seller, kuraklık veya sıcak hava dalgaları gibi hava muhalefetiyle ilgili olaylardan kaynaklanır. Kronik fiziksel riskler ise, deniz seviyesinin yükselmesine, suya erişimin azalmasına, biyolojik çeşitlilik kaybına ve toprak verimliliğindeki değişikliklere yol açabilecek yağış ve sıcaklıktaki değişiklikler dâhil olmak üzere iklim olaylarındaki uzun vadeli değişimlerden kaynaklanır.\n\nBu riskler, varlıklara doğrudan hasar verilmesinden veya tedarik zincirindeki aksamanın dolaylı etkilerinden kaynaklanan maliyetler gibi, işletme için finansal sonuçlar doğurabilir. İşletmenin finansal performansı da suya erişebilirlik, su temini ve su kalitesindeki değişikliklerden ve işletmenin tesislerini, operasyonlarını, tedarik zincirlerini, ulaşım ihtiyaçlarını ve çalışan sağlığı ile güvenliğini etkileyen aşırı sıcaklık değişikliklerinden etkilenebilir.\n"
    }
    
    # Clean old text if necessary
    old_file = os.path.join("TSRS_Madde_Madde/TSRS_2_Ekler/Ek_A", "Ek_A_Tum.txt")
    if os.path.exists(old_file):
        os.remove(old_file)

    for filename, content in data.items():
        with open(os.path.join(out_dir, filename), 'w', encoding='utf-8') as f:
            f.write(content)
            
    print("TSRS 2 Page 13 terms saved successfully.")

if __name__ == "__main__":
    save_tsrs2_page13()
