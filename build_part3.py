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

prs = Presentation('Modul_1_Genel_Cerceve.pptx')

def footer(sl):
    t=sl.shapes.add_textbox(Inches(0.5),Inches(7.0),Inches(12),Inches(0.4))
    p=t.text_frame.paragraphs[0]; p.text="TSRS Modül 1: Genel Çerçeve ve Kapsam"; p.font.size=Pt(9); p.font.color.rgb=GR; p.font.italic=True

def divider(title):
    sl=prs.slides.add_slide(prs.slide_layouts[6]); sl.background.fill.solid(); sl.background.fill.fore_color.rgb=MID
    t=sl.shapes.add_textbox(Inches(1),Inches(2.8),Inches(11),Inches(2)); t.text_frame.word_wrap=True
    p=t.text_frame.paragraphs[0]; p.text=title; p.font.size=Pt(40); p.font.bold=True; p.font.color.rgb=W; p.alignment=PP_ALIGN.CENTER
    footer(sl)

def article(madde, text, std="TSRS 2"):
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

def read(prefix, num):
    path=f"TSRS_Madde_Madde/{prefix}_Maddeler/{prefix}_Madde_{num}.txt"
    if os.path.exists(path):
        with open(path,'r',encoding='utf-8') as f: return f.read().strip()
    return f"Madde {num} metni bulunamadı."

# ========= BÖLÜM 3: TSRS 2 MADDELERİ =========
divider("BÖLÜM 3\nTSRS 2 — İklimle İlgili Açıklamalar\n(Madde 1-5)")

# TSRS 2 Madde 1 — Amaç
article("Madde 1 — TSRS 2'nin Amacı", read("TSRS2",1))

# TSRS 2 Madde 2 — Kapsam
article("Madde 2 — Standardın Kapsamı", read("TSRS2",2))

# TSRS 2 Madde 3 — Uygulanacak Riskler ve Fırsatlar
article("Madde 3 — İklimle İlgili Riskler ve Fırsatlar", read("TSRS2",3))

# Fiziksel vs Geçiş Riskleri Açıklama
content("İklimle İlgili Risk Türleri — Detaylı Karşılaştırma",
"FİZİKSEL RİSKLER (TSRS 2 Madde 3(a)(i)):\n"
"• Akut: Ani ve şiddetli hava olayları — sel, kasırga, orman yangını\n"
"• Kronik: Uzun vadeli iklim değişiklikleri — deniz seviyesi yükselmesi, süregelen kuraklık, sıcaklık artışı\n"
"• Finansal Etki: Varlık hasarı, sigorta maliyeti artışı, tedarik zinciri kesintisi\n\n"
"GEÇİŞ RİSKLERİ (TSRS 2 Madde 3(a)(ii)):\n"
"• Politika ve Düzenleme: Karbon vergileri, emisyon ticaret sistemleri (AB SKDM)\n"
"• Teknoloji: Yeni düşük karbonlu teknolojilere geçiş maliyeti\n"
"• Pazar: Tüketici tercihlerinin değişmesi, karbon yoğun ürünlere talep düşüşü\n"
"• İtibar: Yetersiz iklim eylemi nedeniyle marka değeri kaybı\n\n"
"FIRSATLAR (TSRS 2 Madde 3(b)):\n"
"• Kaynak verimliliği, enerji tasarrufu, yeni pazarlar, yeşil finansman erişimi")

# ÖRNEK: Geçiş Riski — SKDM
img_sl("Pratikte Nasıl Görünür? — Arçelik: Geçiş Riski (SKDM)",
       IMG+"04_Modul1_Arcelik_s29_gecis_riski_SKDM.png",
       "Kaynak: Arçelik TSRS Uyumlu Sürdürülebilirlik Raporu 2024, Sayfa 29")

# ÖRNEK: Fiziksel Risk — Su
img_sl("Pratikte Nasıl Görünür? — Arçelik: Fiziksel Risk (Su Riski)",
       IMG+"05_Modul1_Arcelik_s33_fiziksel_risk_su.png",
       "Kaynak: Arçelik TSRS Uyumlu Sürdürülebilirlik Raporu 2024, Sayfa 33")

# ÖRNEK: Risk Kapsamı Matrisi
img_sl("Pratikte Nasıl Görünür? — Afyon Çimento: Risk Değerlendirme Matrisi",
       IMG+"03_Modul1_Afyon_s09_risk_kapsam.png",
       "Kaynak: Afyon Çimento 2024 TSRS Uyumlu Sürdürülebilirlik Raporu, Sayfa 9")

# TSRS 2 Madde 4 — Gelecekteki Finansal Yeterlilik
article("Madde 4 — Gelecekteki Finansal Yeterliliğe Etkisi", read("TSRS2",4))

# TSRS 2 Madde 5 — Yönetişim Amacı (giriş)
article("Madde 5 — Yönetişim Açıklamalarının Amacı", read("TSRS2",5))

# ÖRNEK: Değer Zinciri
img_sl("Pratikte Nasıl Görünür? — Arçelik: Değer Zinciri",
       IMG+"02_Modul1_Arcelik_s12_deger_zinciri.png",
       "Kaynak: Arçelik TSRS Uyumlu Sürdürülebilirlik Raporu 2024, Sayfa 12")

# ========= BÖLÜM 4: ANAHTAR TERİMLER ve ÖZET =========
divider("BÖLÜM 4\nAnahtar Terimler ve Modül Özeti")

# Anahtar terimler
content("Modül 1 — Anahtar Terimler (Ek A Sözlüğü)",
"Bu modülde geçen temel TSRS terimleri:\n\n"
"• Genel Amaçlı Finansal Raporlar: Belirli bir kullanıcı grubunun gereksinimlerine göre uyarlanmamış, geniş bir kullanıcı kitlesinin ihtiyaçlarını karşılamak üzere hazırlanan raporlar.\n\n"
"• Asli Kullanıcılar: Mevcut ve potansiyel yatırımcılar, borç verenler ve diğer kreditörler.\n\n"
"• İklimle İlgili Fiziksel Riskler: İklim değişikliğinin fiziksel etkilerinden kaynaklanan riskler (akut ve kronik).\n\n"
"• İklimle İlgili Geçiş Riskleri: Düşük karbonlu ekonomiye geçişten kaynaklanan riskler.\n\n"
"• Değer Zinciri: İşletmenin iş modelinde ve faaliyet gösterdiği dış çevrede değer yaratan faaliyetlerin, kaynakların ve ilişkilerin tamamı.\n\n"
"• Sürdürülebilirlikle İlgili Finansal Bilgiler: Finansal yeterliliği etkilemesi beklenen sürdürülebilirlik konularına ilişkin bilgiler.",
"Tam liste için: TSRS 1 Ek A ve TSRS 2 Ek A — Tanımlanan Terimler")

# Özet
content("Modül 1 — Özet",
"Bu modülde öğrendiklerimizi özetleyelim:\n\n"
"✅ İklim değişikliği, şirketlerin finansal performansını doğrudan etkileyen çok boyutlu bir risk ve fırsat kaynağıdır.\n\n"
"✅ TSRS 1, TÜM sürdürülebilirlik konuları için genel açıklama çerçevesini belirler (86 paragraf).\n\n"
"✅ TSRS 2, özellikle İKLİM konusuna odaklanır ve TSRS 1'in genel çerçevesini iklim için detaylandırır (37 paragraf).\n\n"
"✅ Her iki standart da TCFD'nin 4 sütunlu mimarisini (Yönetişim, Strateji, Risk Yönetimi, Metrikler) temel alır.\n\n"
"✅ TSRS raporları, finansal tablolarla AYNI raporlama dönemini kapsar.\n\n"
"✅ Bilginin faydalı olması için 4 niteliksel özelliğe sahip olması gerekir: İhtiyaca uygunluk, gerçeğe uygun sunum, karşılaştırılabilirlik ve doğrulanabilirlik.")

# Sonraki modül
content("Sonraki Modül: Kavramsal Çerçeve",
"Modül 2'de aşağıdaki konular işlenecektir:\n\n"
"• Önemlilik Kavramı (Materiality): Hangi bilgiler açıklanmalı?\n\n"
"• Raporlayan İşletme: Konsolidasyon sınırları ve bağlı ortaklıklar\n\n"
"• Bağlantılı Bilgi: Sürdürülebilirlik bilgileri ile finansal tablolar arasındaki ilişki\n\n"
"• Gerçeğe Uygun Sunum: Bilginin doğruluğu ve tarafsızlığı\n\n"
"Bu kavramlar, TSRS 1'in 11-27. maddeleri ve ilgili Ek B paragrafları çerçevesinde detaylı olarak ele alınacaktır.",
"Devam: Modül 2 — Kavramsal Çerçeve (TSRS 1 Madde 11-27)")

# Kapanış
sl=prs.slides.add_slide(prs.slide_layouts[6]); sl.background.fill.solid(); sl.background.fill.fore_color.rgb=DARK
t=sl.shapes.add_textbox(Inches(1),Inches(2.0),Inches(11),Inches(3)); t.text_frame.word_wrap=True
p=t.text_frame.paragraphs[0]; p.text="Teşekkürler"; p.font.size=Pt(50); p.font.bold=True; p.font.color.rgb=W; p.alignment=PP_ALIGN.CENTER
p2=t.text_frame.add_paragraph(); p2.text="Modül 1: Genel Çerçeve ve TSRS'nin Kapsamı"; p2.font.size=Pt(22); p2.font.color.rgb=LBLUE; p2.alignment=PP_ALIGN.CENTER; p2.space_before=Pt(30)
p3=t.text_frame.add_paragraph(); p3.text="Sorularınız için hazırız."; p3.font.size=Pt(18); p3.font.color.rgb=GR; p3.alignment=PP_ALIGN.CENTER; p3.space_before=Pt(20)

prs.save('Modul_1_Genel_Cerceve.pptx')
print(f"Parça 3 tamamlandı. FINAL — Toplam slayt: {len(prs.slides)}")
