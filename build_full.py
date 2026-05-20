from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os

DARK=RGBColor(0x1B,0x3A,0x4B); MID=RGBColor(0x2C,0x5F,0x7C); W=RGBColor(0xFF,0xFF,0xFF)
GREEN=RGBColor(0x4C,0xAF,0x50); RED=RGBColor(0xF4,0x43,0x36); DT=RGBColor(0x33,0x33,0x33)
GR=RGBColor(0x66,0x66,0x66); BG=RGBColor(0xF5,0xF5,0xF5); BD=RGBColor(0xDD,0xDD,0xDD)
LBLUE=RGBColor(0xD9,0xE8,0xF0)
IMG="/Users/selcukevlice/Desktop/TSRS/örnek ekran görüntüleri/"
BASE="TSRS_Madde_Madde/"

prs=Presentation(); prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)

def footer(sl):
    t=sl.shapes.add_textbox(Inches(0.5),Inches(7.0),Inches(12),Inches(0.4))
    p=t.text_frame.paragraphs[0]; p.text="TSRS Modül 1: Genel Çerçeve ve Kapsam"; p.font.size=Pt(9); p.font.color.rgb=GR; p.font.italic=True

def title_sl(title, sub=""):
    sl=prs.slides.add_slide(prs.slide_layouts[6]); sl.background.fill.solid(); sl.background.fill.fore_color.rgb=DARK
    t=sl.shapes.add_textbox(Inches(1),Inches(2.2),Inches(11),Inches(2)); t.text_frame.word_wrap=True
    p=t.text_frame.paragraphs[0]; p.text=title; p.font.size=Pt(44); p.font.bold=True; p.font.color.rgb=W; p.alignment=PP_ALIGN.CENTER
    if sub:
        p2=t.text_frame.add_paragraph(); p2.text=sub; p2.font.size=Pt(20); p2.font.color.rgb=LBLUE; p2.alignment=PP_ALIGN.CENTER; p2.space_before=Pt(20)

def divider(title):
    sl=prs.slides.add_slide(prs.slide_layouts[6]); sl.background.fill.solid(); sl.background.fill.fore_color.rgb=MID
    t=sl.shapes.add_textbox(Inches(1),Inches(2.8),Inches(11),Inches(2)); t.text_frame.word_wrap=True
    p=t.text_frame.paragraphs[0]; p.text=title; p.font.size=Pt(40); p.font.bold=True; p.font.color.rgb=W; p.alignment=PP_ALIGN.CENTER
    footer(sl)

def content(title, body, note=""):
    sl=prs.slides.add_slide(prs.slide_layouts[6])
    s=sl.shapes.add_shape(1,Inches(0),Inches(0),prs.slide_width,Inches(1.1)); s.fill.solid(); s.fill.fore_color.rgb=DARK; s.line.fill.background()
    t=sl.shapes.add_textbox(Inches(0.5),Inches(0.15),Inches(12),Inches(0.8)); t.text_frame.word_wrap=True
    p=t.text_frame.paragraphs[0]; p.text=title; p.font.size=Pt(26); p.font.bold=True; p.font.color.rgb=W
    t2=sl.shapes.add_textbox(Inches(0.7),Inches(1.4),Inches(11.5),Inches(5.2)); t2.text_frame.word_wrap=True
    p2=t2.text_frame.paragraphs[0]; p2.text=body; p2.font.size=Pt(16); p2.font.color.rgb=DT; p2.line_spacing=Pt(24)
    if note:
        p3=t2.text_frame.add_paragraph(); p3.text=note; p3.font.size=Pt(11); p3.font.color.rgb=GR; p3.font.italic=True; p3.space_before=Pt(20)
    footer(sl)

def art(madde, text, std="TSRS 1"):
    sl=prs.slides.add_slide(prs.slide_layouts[6])
    s=sl.shapes.add_shape(1,Inches(0),Inches(0),prs.slide_width,Inches(1.1)); s.fill.solid(); s.fill.fore_color.rgb=DARK; s.line.fill.background()
    t=sl.shapes.add_textbox(Inches(0.5),Inches(0.15),Inches(10.5),Inches(0.8)); t.text_frame.word_wrap=True
    p=t.text_frame.paragraphs[0]; p.text=f"{std} — {madde}"; p.font.size=Pt(26); p.font.bold=True; p.font.color.rgb=W
    tag=sl.shapes.add_shape(1,Inches(11.5),Inches(0.2),Inches(1.5),Inches(0.6)); tag.fill.solid()
    tag.fill.fore_color.rgb=GREEN if std=="TSRS 1" else RED; tag.line.fill.background()
    tp=tag.text_frame.paragraphs[0]; tp.text=std; tp.font.size=Pt(14); tp.font.bold=True; tp.font.color.rgb=W; tp.alignment=PP_ALIGN.CENTER
    box=sl.shapes.add_shape(1,Inches(0.5),Inches(1.3),Inches(12.3),Inches(5.5)); box.fill.solid(); box.fill.fore_color.rgb=BG; box.line.color.rgb=BD
    bf=box.text_frame; bf.word_wrap=True; bf.margin_left=Inches(0.3); bf.margin_top=Inches(0.2)
    bp=bf.paragraphs[0]; bp.text=text.strip(); bp.font.size=Pt(15); bp.font.color.rgb=DT; bp.line_spacing=Pt(23)
    footer(sl)

def img_sl(title, path, cap=""):
    sl=prs.slides.add_slide(prs.slide_layouts[6])
    s=sl.shapes.add_shape(1,Inches(0),Inches(0),prs.slide_width,Inches(1.1)); s.fill.solid(); s.fill.fore_color.rgb=DARK; s.line.fill.background()
    t=sl.shapes.add_textbox(Inches(0.5),Inches(0.15),Inches(12),Inches(0.8)); t.text_frame.word_wrap=True
    p=t.text_frame.paragraphs[0]; p.text=title; p.font.size=Pt(24); p.font.bold=True; p.font.color.rgb=W
    if os.path.exists(path): sl.shapes.add_picture(path, Inches(0.8),Inches(1.3),Inches(11.5),Inches(5.5))
    if cap:
        t2=sl.shapes.add_textbox(Inches(0.8),Inches(6.9),Inches(11),Inches(0.4))
        p2=t2.text_frame.paragraphs[0]; p2.text=cap; p2.font.size=Pt(10); p2.font.color.rgb=GR; p2.font.italic=True
    footer(sl)

def rd(std_num, madde_num):
    # DOĞRU YOL: TSRS_1_Maddeler/TSRS1_Madde_1.txt
    folder = f"TSRS_{std_num}_Maddeler"
    fname = f"TSRS{std_num}_Madde_{madde_num}.txt"
    path = os.path.join(BASE, folder, fname)
    if os.path.exists(path):
        with open(path,'r',encoding='utf-8') as f:
            txt = f.read().strip()
            print(f"  ✓ {fname} okundu ({len(txt)} karakter)")
            return txt
    print(f"  ✗ DOSYA YOK: {path}")
    return f"[Madde {madde_num} metni bulunamadı]"

print("=== SUNUM OLUŞTURULUYOR ===")

# KAPAK + GÜNDEM
title_sl("Modül 1: Genel Çerçeve ve\nTSRS'nin Kapsamı", "Türkiye Sürdürülebilirlik Raporlama Standartları — Eğitim Programı")
content("Bu Modülde Neler Öğreneceksiniz?",
"1. İklim Krizinin Finansal Boyutu ve Sürdürülebilirlik Raporlamasının Önemi\n\n2. TCFD Mimarisi ve TSRS'nin Uluslararası Kökenleri\n\n3. TSRS 1 — Genel Hükümler: Amaç, Kapsam ve Temel İlkeler (Madde 1-10)\n\n4. TSRS 2 — İklimle İlgili Açıklamalar: Amaç, Kapsam ve Risk Türleri (Madde 1-5)\n\n5. Gerçek Şirket Uygulamaları: Arçelik ve Afyon Çimento Örnekleri\n\n6. Anahtar Terimler ve Modül Özeti")

# BÖLÜM 1
divider("BÖLÜM 1\nİklim Krizi ve Raporlama Çerçeveleri")
content("İklim Değişikliğinin Finansal Etkileri",
"Küresel iklim değişikliği, işletmelerin finansal performansını doğrudan etkileyen çok boyutlu bir risk kaynağıdır.\n\n• Fiziksel Riskler: Aşırı hava olayları (sel, kuraklık, fırtına), deniz seviyesi yükselmesi, su stresi — doğrudan varlık hasarı ve operasyonel kesinti.\n\n• Geçiş Riskleri: Karbon vergileri, emisyon ticaret sistemleri (AB SKDM gibi), düzenleyici değişiklikler — maliyet artışları ve stranded asset riski.\n\n• Fırsatlar: Enerji verimliliği, yenilenebilir enerji yatırımları, yeşil ürünler — yeni pazar ve gelir fırsatları.\n\nBu nedenle yatırımcılar ve kreditörler, şirketlerin iklim risklerini nasıl yönettiğini bilmek istiyor. TSRS bu bilgi ihtiyacını karşılamak için tasarlandı.",
"Kaynak: TCFD Final Report, 2017 / ISSB IFRS S1-S2, 2023")

content("Sürdürülebilirlik Raporlamasının Evrimi",
"Sürdürülebilirlik raporlaması, gönüllü girişimlerden zorunlu standartlara doğru evrilmiştir:\n\n• 2015 — Paris İklim Anlaşması: Küresel sıcaklık artışını 1.5°C ile sınırlama hedefi.\n\n• 2017 — TCFD: G20 bünyesinde oluşturulan iklim açıklama çerçevesi. 4 temel sütun: Yönetişim, Strateji, Risk Yönetimi, Metrikler ve Hedefler.\n\n• 2023 — ISSB (IFRS S1 & S2): TCFD mimarisini temel alarak küresel düzeyde zorunlu sürdürülebilirlik raporlama standartları yayımlandı.\n\n• 2024 — TSRS 1 & TSRS 2: Türkiye, KGK aracılığıyla ISSB standartlarını Türk mevzuatına uyarlayarak TSRS'leri yayımladı.")

content("TCFD Mimarisi — TSRS'nin Temel Yapısı",
"TSRS 1 ve TSRS 2, TCFD'nin 4 temel sütununu birebir benimsemiştir:\n\n┌─────────────┬─────────────┬─────────────┬─────────────────────┐\n│  YÖNETİŞİM    │   STRATEJİ      │  RİSK YÖNETİMİ │  METRİKLER VE HEDEFLER │\n├─────────────┼─────────────┼─────────────┼─────────────────────┤\n│  İşletmenin      │  Risk ve fırsatların │ Riskleri belirleme, │  Performansı ölçmek     │\n│  sürdürülebilirlik │  iş modeli ve      │ değerlendirme ve  │  ve izlemek için            │\n│  konularını nasıl  │  stratejiye etkisi  │ önceliklendirme   │  kullanılan göstergeler   │\n│  yönettiği          │                         │ süreçleri              │  ve belirlenen hedefler  │\n└─────────────┴─────────────┴─────────────┴─────────────────────┘\n\nBu dört sütun, TSRS 1'de genel sürdürülebilirlik için, TSRS 2'de ise iklim özelinde uygulanır.")

content("Finansal Raporlama ve Sürdürülebilirlik Raporlaması Farkı",
"FİNANSAL TABLOLAR:\n• Raporlama biriminin varlıkları, borçları, öz sermayesi, gelirleri ve giderleri hakkında bilgi verir.\n• Geçmişe dönük finansal durumu yansıtır.\n\nSÜRDÜRÜLEBİLİRLİK BİLGİLENDİRMELERİ (TSRS Kapsamı):\n• Finansal tabloların dışında yer alır, ancak genel amaçlı finansal raporlamanın bir parçasıdır.\n• İşletmenin faaliyetleriyle ilgili finansal riskleri/fırsatları açıklar.\n• Geleceğe yönelik beklentiler ve belirsizlikler hakkında bilgi sunar.\n• Yatırımcıların, kreditörlerin ve diğer kullanıcıların karar vermesine yardımcı olur.\n\nÖnemli: TSRS raporları, finansal tablolarla AYNI raporlama dönemini kapsar ve birlikte sunulur.")

content("TSRS 1 ve TSRS 2 — Standart Yapıları",
"TSRS 1 — Sürdürülebilirlikle İlgili Finansal Bilgilerin Açıklanmasına İlişkin Genel Hükümler\n• 86 paragraf (madde) + 5 Ek (A: Terimler, B: Rehber, C: Kaynaklar, D: Niteliksel Özellikler, E: Geçiş)\n• TÜM sürdürülebilirlik konularını kapsar (iklim, su, biyoçeşitlilik, sosyal vb.)\n\nTSRS 2 — İklimle İlgili Açıklamalar\n• 37 paragraf (madde) + 3 Ek (A: Terimler, B: Uygulama Rehberi, C: Geçiş)\n• Sadece İKLİM konusuna odaklanır\n• TSRS 1'in genel çerçevesini iklim özelinde detaylandırır\n\nİki standart birlikte uygulanır: TSRS 1 genel kuralları belirler, TSRS 2 iklim için özel gereklilikleri tanımlar.")

# BÖLÜM 2 — TSRS 1 MADDELERİ
print("\n--- TSRS 1 Maddeleri ---")
divider("BÖLÜM 2\nTSRS 1 — Genel Hükümler\n(Madde 1-10)")
art("Madde 1 — Standardın Amacı", rd(1,1))
art("Madde 2 — Finansal Yeterliliğe Etki Eden Faktörler", rd(1,2))
art("Madde 3 — Standardın Kapsamı", rd(1,3))
art("Madde 4 — Açıklamaların Hazırlanması ve Sunumu", rd(1,4))
img_sl("Pratikte — Arçelik: Amaç ve Kapsam", IMG+"01_Modul1_Arcelik_s04_amac_kapsam.png", "Kaynak: Arçelik TSRS Uyumlu Sürdürülebilirlik Raporu 2024, s.4")
art("Madde 5 — TSRS Uygulama Zorunluluğu", rd(1,5))
art("Madde 6 — Risk ve Fırsatların Belirlenmesi", rd(1,6))
art("Madde 7 — Diğer TSRS'lerin Uygulanması", rd(1,7))
art("Madde 8 — Finansal Tablolarla Bağlantı", rd(1,8))
art("Madde 9 — Kâr Amaçlı İşletmeler İçin Uygulama", rd(1,9))
art("Madde 10 — Faydalı Bilginin Niteliksel Özellikleri", rd(1,10))
content("Madde 10 — Niteliksel Özellikler Detayı (Ek D)",
"TSRS 1 Madde 10, bilginin faydalı olması için dört temel niteliksel özellik arar:\n\n1. İHTİYACA UYGUNLUK: Bilgi, kullanıcıların kararlarını değiştirebilecek nitelikte olmalıdır.\n\n2. GERÇEĞE UYGUN SUNUM: Bilgi, ekonomik gerçekliği tam, tarafsız ve hatasız yansıtmalıdır.\n\n3. KARŞILAŞTIRILABİLİRLİK: Bilgi, dönemler arası ve işletmeler arası karşılaştırmaya elverişli olmalıdır.\n\n4. DOĞRULANABİLİRLİK: Bilginin doğruluğu bağımsız gözlemciler tarafından teyit edilebilmelidir.\n\nBu özellikler, TSRS 1 Ek D'de detaylı olarak açıklanmıştır.",
"Bkz. TSRS 1 — Ek D: Sürdürülebilirlikle İlgili Faydalı Finansal Bilginin Niteliksel Özellikleri")

# BÖLÜM 3 — TSRS 2 MADDELERİ
print("\n--- TSRS 2 Maddeleri ---")
divider("BÖLÜM 3\nTSRS 2 — İklimle İlgili Açıklamalar\n(Madde 1-5)")
art("Madde 1 — TSRS 2'nin Amacı", rd(2,1), "TSRS 2")
art("Madde 2 — Standardın Kapsamı", rd(2,2), "TSRS 2")
art("Madde 3 — İklimle İlgili Riskler ve Fırsatlar", rd(2,3), "TSRS 2")
content("İklimle İlgili Risk Türleri — Detaylı Karşılaştırma",
"FİZİKSEL RİSKLER (TSRS 2 Madde 3(a)(i)):\n• Akut: Ani ve şiddetli hava olayları — sel, kasırga, orman yangını\n• Kronik: Uzun vadeli iklim değişiklikleri — deniz seviyesi yükselmesi, kuraklık\n• Finansal Etki: Varlık hasarı, sigorta maliyeti artışı, tedarik zinciri kesintisi\n\nGEÇİŞ RİSKLERİ (TSRS 2 Madde 3(a)(ii)):\n• Politika ve Düzenleme: Karbon vergileri, emisyon ticaret sistemleri (AB SKDM)\n• Teknoloji: Yeni düşük karbonlu teknolojilere geçiş maliyeti\n• Pazar: Tüketici tercihlerinin değişmesi, karbon yoğun ürünlere talep düşüşü\n• İtibar: Yetersiz iklim eylemi nedeniyle marka değeri kaybı\n\nFIRSATLAR (TSRS 2 Madde 3(b)):\n• Kaynak verimliliği, enerji tasarrufu, yeni pazarlar, yeşil finansman erişimi")

img_sl("Pratikte — Arçelik: Geçiş Riski (SKDM)", IMG+"04_Modul1_Arcelik_s29_gecis_riski_SKDM.png", "Arçelik TSRS Raporu 2024, s.29")
img_sl("Pratikte — Arçelik: Fiziksel Risk (Su Riski)", IMG+"05_Modul1_Arcelik_s33_fiziksel_risk_su.png", "Arçelik TSRS Raporu 2024, s.33")
img_sl("Pratikte — Afyon Çimento: Risk Matrisi", IMG+"03_Modul1_Afyon_s09_risk_kapsam.png", "Afyon Çimento TSRS Raporu 2024, s.9")
art("Madde 4 — Gelecekteki Finansal Yeterliliğe Etkisi", rd(2,4), "TSRS 2")
art("Madde 5 — Yönetişim Açıklamalarının Amacı", rd(2,5), "TSRS 2")
img_sl("Pratikte — Arçelik: Değer Zinciri", IMG+"02_Modul1_Arcelik_s12_deger_zinciri.png", "Arçelik TSRS Raporu 2024, s.12")

# BÖLÜM 4 — ÖZET
divider("BÖLÜM 4\nAnahtar Terimler ve Modül Özeti")
content("Modül 1 — Anahtar Terimler (Ek A Sözlüğü)",
"Bu modülde geçen temel TSRS terimleri:\n\n• Genel Amaçlı Finansal Raporlar: Belirli bir kullanıcı grubunun gereksinimlerine göre uyarlanmamış, geniş bir kullanıcı kitlesinin ihtiyaçlarını karşılamak üzere hazırlanan raporlar.\n\n• Asli Kullanıcılar: Mevcut ve potansiyel yatırımcılar, borç verenler ve diğer kreditörler.\n\n• İklimle İlgili Fiziksel Riskler: İklim değişikliğinin fiziksel etkilerinden kaynaklanan riskler (akut ve kronik).\n\n• İklimle İlgili Geçiş Riskleri: Düşük karbonlu ekonomiye geçişten kaynaklanan riskler.\n\n• Değer Zinciri: İşletmenin iş modelinde ve faaliyet gösterdiği dış çevrede değer yaratan faaliyetlerin, kaynakların ve ilişkilerin tamamı.",
"Tam liste: TSRS 1 Ek A ve TSRS 2 Ek A — Tanımlanan Terimler")

content("Modül 1 — Özet",
"Bu modülde öğrendiklerimizi özetleyelim:\n\n✅ İklim değişikliği, şirketlerin finansal performansını doğrudan etkileyen çok boyutlu bir risk kaynağıdır.\n\n✅ TSRS 1, TÜM sürdürülebilirlik konuları için genel açıklama çerçevesini belirler (86 paragraf).\n\n✅ TSRS 2, özellikle İKLİM konusuna odaklanır ve TSRS 1'in genel çerçevesini detaylandırır (37 paragraf).\n\n✅ Her iki standart da TCFD'nin 4 sütunlu mimarisini temel alır.\n\n✅ TSRS raporları, finansal tablolarla AYNI raporlama dönemini kapsar.\n\n✅ Bilginin faydalı olması için 4 niteliksel özellik gerekir.")

content("Sonraki Modül: Kavramsal Çerçeve",
"Modül 2'de aşağıdaki konular işlenecektir:\n\n• Önemlilik Kavramı (Materiality): Hangi bilgiler açıklanmalı?\n\n• Raporlayan İşletme: Konsolidasyon sınırları ve bağlı ortaklıklar\n\n• Bağlantılı Bilgi: Sürdürülebilirlik bilgileri ile finansal tablolar arasındaki ilişki\n\n• Gerçeğe Uygun Sunum: Bilginin doğruluğu ve tarafsızlığı\n\nBu kavramlar, TSRS 1'in 11-27. maddeleri ve ilgili Ek B paragrafları çerçevesinde ele alınacaktır.",
"Devam: Modül 2 — Kavramsal Çerçeve (TSRS 1 Madde 11-27)")

# KAPANIŞ
sl=prs.slides.add_slide(prs.slide_layouts[6]); sl.background.fill.solid(); sl.background.fill.fore_color.rgb=DARK
t=sl.shapes.add_textbox(Inches(1),Inches(2.0),Inches(11),Inches(3)); t.text_frame.word_wrap=True
p=t.text_frame.paragraphs[0]; p.text="Teşekkürler"; p.font.size=Pt(50); p.font.bold=True; p.font.color.rgb=W; p.alignment=PP_ALIGN.CENTER
p2=t.text_frame.add_paragraph(); p2.text="Modül 1: Genel Çerçeve ve TSRS'nin Kapsamı"; p2.font.size=Pt(22); p2.font.color.rgb=LBLUE; p2.alignment=PP_ALIGN.CENTER; p2.space_before=Pt(30)
p3=t.text_frame.add_paragraph(); p3.text="Sorularınız için hazırız."; p3.font.size=Pt(18); p3.font.color.rgb=GR; p3.alignment=PP_ALIGN.CENTER; p3.space_before=Pt(20)

prs.save('Modul_1_Genel_Cerceve.pptx')
print(f"\n=== TAMAMLANDI! Toplam slayt: {len(prs.slides)} ===")
