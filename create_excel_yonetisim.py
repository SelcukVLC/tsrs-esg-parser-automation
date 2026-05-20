import pandas as pd

# Hardcoding the exact text from TSRS1_04_Yonetisim.txt to ensure 100% zero hallucination for the demo
data = [
    {
        "Eğitim Modülü": "Modül 4: Yönetişim",
        "Standart": "TSRS 1",
        "Madde No": "Madde 26",
        "Ana Konu / Başlık": "Yönetişimin Amacı",
        "Orijinal Mevzuat Metni": "Yönetişime ilişkin sürdürülebilirlikle ilgili finansal açıklamaların amacı, genel amaçlı finansal raporların kullanıcılarının, işletmenin sürdürülebilirlikle ilgili risk ve fırsatları izlemek, yönetmek ve denetlemek için kullandığı yönetişim süreçlerini, kontrollerini ve prosedürlerini anlamalarını sağlamaktır.",
        "Eğitmen Özeti (Hap Bilgi)": "Şirketlerin sürdürülebilirlik risklerini kimin ve nasıl denetlediğini şeffafça açıklamak ana amaçtır."
    },
    {
        "Eğitim Modülü": "Modül 4: Yönetişim",
        "Standart": "TSRS 1",
        "Madde No": "Madde 27",
        "Ana Konu / Başlık": "Açıklama Yükümlülükleri",
        "Orijinal Mevzuat Metni": "Bu amaca ulaşmak için işletme aşağıdakilere ilişkin bilgileri açıklar:",
        "Eğitmen Özeti (Hap Bilgi)": "Aşağıdaki bilgilerin raporda yer alması zorunludur:"
    },
    {
        "Eğitim Modülü": "Modül 4: Yönetişim",
        "Standart": "TSRS 1",
        "Madde No": "Madde 27 (a)",
        "Ana Konu / Başlık": "Yönetişim Organı / Sorumlu Kişiler",
        "Orijinal Mevzuat Metni": "Yönetişim organı/organları (üst yönetimden sorumlu bir kurulu, komiteyi veya eşdeğer bir organı içerebilir) veya sürdürülebilirlikle ilgili risk ve fırsatların gözetiminden sorumlu kişi/kişiler. İşletme özellikle, söz konusu organı/organları veya kişi/kişileri belirler ve aşağıdakilere ilişkin bilgileri açıklar:",
        "Eğitmen Özeti (Hap Bilgi)": "Sürdürülebilirlikten kim sorumlu? Yönetim kurulu mu, özel bir komite mi? Bunlar açıkça belirtilmeli."
    },
    {
        "Eğitim Modülü": "Modül 4: Yönetişim",
        "Standart": "TSRS 1",
        "Madde No": "Madde 27 (a) (i)",
        "Ana Konu / Başlık": "Görev Tanımı ve Yetkiler",
        "Orijinal Mevzuat Metni": "Sürdürülebilirlikle ilgili risk ve fırsatlara ilişkin sorumlulukların; görev tanımına, yetkilere, iş tanımlarına ve ilgili organ/organlar veya kişi/kişiler için geçerli olan ilgili diğer politikalara nasıl yansıtıldığı,",
        "Eğitmen Özeti (Hap Bilgi)": "Sorumlu kişilerin veya komitelerin görev ve yetki tanımları rapora yazılmalıdır."
    },
    {
        "Eğitim Modülü": "Modül 4: Yönetişim",
        "Standart": "TSRS 1",
        "Madde No": "Madde 27 (a) (ii)",
        "Ana Konu / Başlık": "Beceri ve Yetkinlikler",
        "Orijinal Mevzuat Metni": "Organların veya kişilerin; sürdürülebilirlikle ilgili risk ve fırsatlara karşılık vermek üzere tasarlanmış stratejileri denetlemek için uygun beceri ve yetkinliklerinin mevcut olup olmadığına veya bunların geliştirilip geliştirilmeyeceğine nasıl karar verdikleri,",
        "Eğitmen Özeti (Hap Bilgi)": "Yönetim kurulunda bu işten anlayan (yetkinlik sahibi) birileri var mı? Varsa kimler?"
    },
    {
        "Eğitim Modülü": "Modül 4: Yönetişim",
        "Standart": "TSRS 1",
        "Madde No": "Madde 27 (a) (iii)",
        "Ana Konu / Başlık": "Bilgilendirme Sıklığı",
        "Orijinal Mevzuat Metni": "Organların veya kişilerin sürdürülebilirlikle ilgili risk ve fırsatlar hakkında nasıl ve ne sıklıkta bilgilendirildikleri,",
        "Eğitmen Özeti (Hap Bilgi)": "Kurul veya komite bu konuları görüşmek için ayda bir mi, yılda bir mi toplanıyor?"
    },
    {
        "Eğitim Modülü": "Modül 4: Yönetişim",
        "Standart": "TSRS 1",
        "Madde No": "Madde 27 (b)",
        "Ana Konu / Başlık": "İcra/Yönetim Seviyesindeki Görevler",
        "Orijinal Mevzuat Metni": "Aşağıdakilere ilişkin bilgiler de dâhil olmak üzere, sürdürülebilirlikle ilgili risk ve fırsatları izlemek, yönetmek ve denetlemek için kullanılan yönetişim süreçlerinde, kontrollerde ve prosedürlerde yönetimin görevi:",
        "Eğitmen Özeti (Hap Bilgi)": "Sadece yönetim kurulu değil, genel müdürlük/icra seviyesindeki yöneticilerin de (CEO, CFO) görevleri açıklanmalıdır."
    }
]

df = pd.DataFrame(data)

# Create an Excel writer with xlsxwriter
writer = pd.ExcelWriter('TSRS_Yonetisim_Ornek_Kontrol.xlsx', engine='xlsxwriter')
df.to_excel(writer, sheet_name='TSRS_1_Yonetisim', index=False)

# Get the xlsxwriter workbook and worksheet objects
workbook  = writer.book
worksheet = writer.sheets['TSRS_1_Yonetisim']

# Add some cell formats
header_format = workbook.add_format({'bold': True, 'text_wrap': True, 'valign': 'top', 'fg_color': '#D7E4BC', 'border': 1})
cell_format = workbook.add_format({'text_wrap': True, 'valign': 'top', 'border': 1})

# Write the column headers with the defined format
for col_num, value in enumerate(df.columns.values):
    worksheet.write(0, col_num, value, header_format)

# Format the columns width and cell format
worksheet.set_column('A:B', 15, cell_format)
worksheet.set_column('C:C', 25, cell_format)
worksheet.set_column('D:D', 60, cell_format) # Orijinal Metin geniş
worksheet.set_column('E:E', 40, cell_format) # Eğitmen Özeti geniş

writer.close()
print("TSRS_Yonetisim_Ornek_Kontrol.xlsx başarıyla oluşturuldu.")
