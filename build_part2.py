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

def article(madde, text, std="TSRS 1"):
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
    path=f"TSRS_Madde_Madde/{prefix.replace("TSRS","TSRS_")}_Maddeler/{prefix}_Madde_{num}.txt"
    if os.path.exists(path):
        with open(path,'r',encoding='utf-8') as f: return f.read().strip()
    return f"Madde {num} metni bulunamadı."

# ========= BÖLÜM 2: TSRS 1 MADDELERİ =========
divider("BÖLÜM 2\nTSRS 1 — Genel Hükümler\n(Madde 1-10)")

# Madde 1 — Amaç
article("Madde 1 — Standardın Amacı", read("TSRS1",1))

# Madde 2 — Finansal Yeterlilik
article("Madde 2 — Finansal Yeterliliğe Etki Eden Faktörler", read("TSRS1",2))

# Madde 3 — Kapsam
article("Madde 3 — Standardın Kapsamı", read("TSRS1",3))

# Madde 4 — Açıklamaların Hazırlanması
article("Madde 4 — Açıklamaların Hazırlanması ve Sunumu", read("TSRS1",4))

# ÖRNEK: Arçelik Kapsam
img_sl("Pratikte Nasıl Görünür? — Arçelik: Amaç ve Kapsam",
       IMG+"01_Modul1_Arcelik_s04_amac_kapsam.png",
       "Kaynak: Arçelik TSRS Uyumlu Sürdürülebilirlik Raporu 2024, Sayfa 4")

# Madde 5 — TSRS Uygulama Zorunluluğu
article("Madde 5 — TSRS Uygulama Zorunluluğu", read("TSRS1",5))

# Madde 6 — Risklerin Belirlenmesi
article("Madde 6 — Sürdürülebilirlikle İlgili Risk ve Fırsatların Belirlenmesi", read("TSRS1",6))

# Madde 7 — Diğer TSRS'lerin Rolü
article("Madde 7 — Diğer TSRS'lerin Uygulanması", read("TSRS1",7))

# Madde 8 — Finansal Tablolarla İlişki
article("Madde 8 — Finansal Tablolarla Bağlantı", read("TSRS1",8))

# Madde 9 — Uygulama Alanı
article("Madde 9 — Kâr Amaçlı İşletmeler İçin Uygulama", read("TSRS1",9))

# Madde 10 — Niteliksel Özellikler
article("Madde 10 — Faydalı Bilginin Niteliksel Özellikleri", read("TSRS1",10),
       )

# Niteliksel özellikler açıklama slaytı
content("Madde 10 — Niteliksel Özellikler Detayı (Ek D Referansı)",
"TSRS 1 Madde 10, bilginin faydalı olması için dört temel niteliksel özellik arar:\n\n"
"1. İHTİYACA UYGUNLUK: Bilgi, kullanıcıların kararlarını değiştirebilecek nitelikte olmalıdır.\n\n"
"2. GERÇEĞE UYGUN SUNUM: Bilgi, ekonomik gerçekliği tam, tarafsız ve hatasız yansıtmalıdır.\n\n"
"3. KARŞILAŞTIRILABİLİRLİK: Bilgi, dönemler arası ve işletmeler arası karşılaştırmaya elverişli olmalıdır.\n\n"
"4. DOĞRULANABİLİRLİK: Bilginin doğruluğu bağımsız gözlemciler tarafından teyit edilebilmelidir.\n\n"
"Bu özellikler, TSRS 1 Ek D'de detaylı olarak açıklanmıştır.",
"Bkz. TSRS 1 — Ek D: Sürdürülebilirlikle İlgili Faydalı Finansal Bilginin Niteliksel Özellikleri")

prs.save('Modul_1_Genel_Cerceve.pptx')
print(f"Parça 2 tamamlandı. Toplam slayt: {len(prs.slides)}")
