from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os

# Renkler
DARK = RGBColor(0x1B,0x3A,0x4B)
MID = RGBColor(0x2C,0x5F,0x7C)
LBLUE = RGBColor(0xD9,0xE8,0xF0)
GREEN = RGBColor(0x4C,0xAF,0x50)
RED = RGBColor(0xF4,0x43,0x36)
W = RGBColor(0xFF,0xFF,0xFF)
DT = RGBColor(0x33,0x33,0x33)
GR = RGBColor(0x66,0x66,0x66)
BG = RGBColor(0xF5,0xF5,0xF5)
BORDER = RGBColor(0xDD,0xDD,0xDD)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
IMG = "/Users/selcukevlice/Desktop/TSRS/örnek ekran görüntüleri/"

def footer(sl):
    t = sl.shapes.add_textbox(Inches(0.5),Inches(7.0),Inches(12),Inches(0.4))
    p = t.text_frame.paragraphs[0]
    p.text = "TSRS Modül 1: Genel Çerçeve ve Kapsam"
    p.font.size=Pt(9); p.font.color.rgb=GR; p.font.italic=True

def title_sl(title, sub=""):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    sl.background.fill.solid(); sl.background.fill.fore_color.rgb=DARK
    t = sl.shapes.add_textbox(Inches(1),Inches(2.2),Inches(11),Inches(2))
    t.text_frame.word_wrap=True
    p=t.text_frame.paragraphs[0]; p.text=title; p.font.size=Pt(44); p.font.bold=True; p.font.color.rgb=W; p.alignment=PP_ALIGN.CENTER
    if sub:
        p2=t.text_frame.add_paragraph(); p2.text=sub; p2.font.size=Pt(20); p2.font.color.rgb=LBLUE; p2.alignment=PP_ALIGN.CENTER; p2.space_before=Pt(20)

def divider(title):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    sl.background.fill.solid(); sl.background.fill.fore_color.rgb=MID
    t = sl.shapes.add_textbox(Inches(1),Inches(2.8),Inches(11),Inches(2))
    t.text_frame.word_wrap=True
    p=t.text_frame.paragraphs[0]; p.text=title; p.font.size=Pt(40); p.font.bold=True; p.font.color.rgb=W; p.alignment=PP_ALIGN.CENTER
    footer(sl)

def content(title, body, note=""):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    s=sl.shapes.add_shape(1,Inches(0),Inches(0),prs.slide_width,Inches(1.1)); s.fill.solid(); s.fill.fore_color.rgb=DARK; s.line.fill.background()
    t=sl.shapes.add_textbox(Inches(0.5),Inches(0.15),Inches(12),Inches(0.8)); t.text_frame.word_wrap=True
    p=t.text_frame.paragraphs[0]; p.text=title; p.font.size=Pt(26); p.font.bold=True; p.font.color.rgb=W
    t2=sl.shapes.add_textbox(Inches(0.7),Inches(1.4),Inches(11.5),Inches(5.2)); t2.text_frame.word_wrap=True
    p2=t2.text_frame.paragraphs[0]; p2.text=body; p2.font.size=Pt(16); p2.font.color.rgb=DT; p2.line_spacing=Pt(24)
    if note:
        p3=t2.text_frame.add_paragraph(); p3.text=note; p3.font.size=Pt(11); p3.font.color.rgb=GR; p3.font.italic=True; p3.space_before=Pt(20)
    footer(sl)

def article(madde, text, std="TSRS 1"):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    s=sl.shapes.add_shape(1,Inches(0),Inches(0),prs.slide_width,Inches(1.1)); s.fill.solid(); s.fill.fore_color.rgb=DARK; s.line.fill.background()
    t=sl.shapes.add_textbox(Inches(0.5),Inches(0.15),Inches(10.5),Inches(0.8)); t.text_frame.word_wrap=True
    p=t.text_frame.paragraphs[0]; p.text=f"{std} — {madde}"; p.font.size=Pt(26); p.font.bold=True; p.font.color.rgb=W
    tag=sl.shapes.add_shape(1,Inches(11.5),Inches(0.2),Inches(1.5),Inches(0.6)); tag.fill.solid()
    tag.fill.fore_color.rgb=GREEN if std=="TSRS 1" else RED; tag.line.fill.background()
    tp=tag.text_frame.paragraphs[0]; tp.text=std; tp.font.size=Pt(14); tp.font.bold=True; tp.font.color.rgb=W; tp.alignment=PP_ALIGN.CENTER
    box=sl.shapes.add_shape(1,Inches(0.5),Inches(1.3),Inches(12.3),Inches(5.5)); box.fill.solid(); box.fill.fore_color.rgb=BG; box.line.color.rgb=BORDER
    bf=box.text_frame; bf.word_wrap=True; bf.margin_left=Inches(0.3); bf.margin_top=Inches(0.2)
    bp=bf.paragraphs[0]; bp.text=text.strip(); bp.font.size=Pt(15); bp.font.color.rgb=DT; bp.line_spacing=Pt(23)
    footer(sl)

def img_sl(title, path, cap=""):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    s=sl.shapes.add_shape(1,Inches(0),Inches(0),prs.slide_width,Inches(1.1)); s.fill.solid(); s.fill.fore_color.rgb=DARK; s.line.fill.background()
    t=sl.shapes.add_textbox(Inches(0.5),Inches(0.15),Inches(12),Inches(0.8)); t.text_frame.word_wrap=True
    p=t.text_frame.paragraphs[0]; p.text=title; p.font.size=Pt(24); p.font.bold=True; p.font.color.rgb=W
    if os.path.exists(path): sl.shapes.add_picture(path, Inches(0.8),Inches(1.3),Inches(11.5),Inches(5.5))
    if cap:
        t2=sl.shapes.add_textbox(Inches(0.8),Inches(6.9),Inches(11),Inches(0.4))
        p2=t2.text_frame.paragraphs[0]; p2.text=cap; p2.font.size=Pt(10); p2.font.color.rgb=GR; p2.font.italic=True
    footer(sl)

def read_art(std_prefix, num):
    path = f"TSRS_Madde_Madde/{std_prefix}_Maddeler/{std_prefix}_Madde_{num}.txt"
    if os.path.exists(path):
        with open(path,'r',encoding='utf-8') as f: return f.read().strip()
    return ""

# =========== SLAYTLAR ===========
# 1. KAPAK
title_sl("Modül 1: Genel Çerçeve ve\nTSRS'nin Kapsamı", "Türkiye Sürdürülebilirlik Raporlama Standartları — Eğitim Programı")

# 2. GÜNDEM
content("Bu Modülde Neler Öğreneceksiniz?",
"1. İklim Krizinin Finansal Boyutu ve Sürdürülebilirlik Raporlamasının Önemi\n\n"
"2. TCFD Mimarisi ve TSRS'nin Uluslararası Kökenleri\n\n"
"3. TSRS 1 — Genel Hükümler: Amaç, Kapsam ve Temel İlkeler (Madde 1-10)\n\n"
"4. TSRS 2 — İklimle İlgili Açıklamalar: Amaç, Kapsam ve Risk Türleri (Madde 1-5)\n\n"
"5. Gerçek Şirket Uygulamaları: Arçelik ve Afyon Çimento Örnekleri\n\n"
"6. Anahtar Terimler ve Modül Özeti")

# 3. BÖLÜM AYIRICI — Giriş
divider("BÖLÜM 1\nİklim Krizi ve Raporlama Çerçeveleri")

# 4. İklim Krizi Neden Önemli
content("İklim Değişikliğinin Finansal Etkileri",
"Küresel iklim değişikliği, işletmelerin finansal performansını doğrudan etkileyen çok boyutlu bir risk kaynağıdır.\n\n"
"• Fiziksel Riskler: Aşırı hava olayları (sel, kuraklık, fırtına), deniz seviyesi yükselmesi, su stresi — doğrudan varlık hasarı ve operasyonel kesinti.\n\n"
"• Geçiş Riskleri: Karbon vergileri, emisyon ticaret sistemleri (AB SKDM gibi), düzenleyici değişiklikler — maliyet artışları ve stranded asset riski.\n\n"
"• Fırsatlar: Enerji verimliliği, yenilenebilir enerji yatırımları, yeşil ürünler — yeni pazar ve gelir fırsatları.\n\n"
"Bu nedenle yatırımcılar ve kreditörler, şirketlerin iklim risklerini nasıl yönettiğini bilmek istiyor. TSRS bu bilgi ihtiyacını karşılamak için tasarlandı.",
"Kaynak: TCFD Final Report, 2017 / ISSB IFRS S1-S2, 2023")

# 5. Raporlama Çerçevelerinin Evrimi
content("Sürdürülebilirlik Raporlamasının Evrimi",
"Sürdürülebilirlik raporlaması, gönüllü girişimlerden zorunlu standartlara doğru evrilmiştir:\n\n"
"• 2015 — Paris İklim Anlaşması: Küresel sıcaklık artışını 1.5°C ile sınırlama hedefi.\n\n"
"• 2017 — TCFD (Task Force on Climate-related Financial Disclosures): G20 bünyesinde oluşturulan iklim açıklama çerçevesi. 4 temel sütun: Yönetişim, Strateji, Risk Yönetimi, Metrikler ve Hedefler.\n\n"
"• 2023 — ISSB (IFRS S1 & S2): TCFD mimarisini temel alarak küresel düzeyde zorunlu sürdürülebilirlik raporlama standartları yayımlandı.\n\n"
"• 2024 — TSRS 1 & TSRS 2: Türkiye, KGK aracılığıyla ISSB standartlarını Türk mevzuatına uyarlayarak TSRS'leri yayımladı.",
"Kaynak: IFRS Foundation, KGK Resmi Gazete 2024")

# 6. TCFD 4 Sütun Mimarisi
content("TCFD Mimarisi — TSRS'nin Temel Yapısı",
"TSRS 1 ve TSRS 2, TCFD'nin 4 temel sütununu birebir benimsemiştir:\n\n"
"┌─────────────┬─────────────┬─────────────┬─────────────────────┐\n"
"│  YÖNETİŞİM    │   STRATEJİ      │  RİSK YÖNETİMİ │  METRİKLER VE HEDEFLER │\n"
"├─────────────┼─────────────┼─────────────┼─────────────────────┤\n"
"│  İşletmenin      │  Risk ve fırsatların │ Riskleri belirleme, │  Performansı ölçmek     │\n"
"│  sürdürülebilirlik │  iş modeli ve      │ değerlendirme ve  │  ve izlemek için            │\n"
"│  konularını nasıl  │  stratejiye etkisi  │ önceliklendirme   │  kullanılan göstergeler   │\n"
"│  yönettiği          │                         │ süreçleri              │  ve belirlenen hedefler  │\n"
"└─────────────┴─────────────┴─────────────┴─────────────────────┘\n\n"
"Bu dört sütun, TSRS 1'de genel sürdürülebilirlik için, TSRS 2'de ise iklim özelinde uygulanır.")

# 7. Finansal Raporlama vs Sürdürülebilirlik Raporlaması
content("Finansal Raporlama ve Sürdürülebilirlik Raporlaması Farkı",
"FİNANSAL TABLOLAR:\n"
"• Raporlama biriminin varlıkları, borçları, öz sermayesi, gelirleri ve giderleri hakkında bilgi verir.\n"
"• Geçmişe dönük finansal durumu yansıtır.\n\n"
"SÜRDÜRÜLEBİLİRLİK BİLGİLENDİRMELERİ (TSRS Kapsamı):\n"
"• Finansal tabloların dışında yer alır, ancak genel amaçlı finansal raporlamanın bir parçasıdır.\n"
"• İşletmenin faaliyetleriyle ilgili finansal riskleri/fırsatları açıklar.\n"
"• Geleceğe yönelik beklentiler ve belirsizlikler hakkında bilgi sunar.\n"
"• Yatırımcıların, kreditörlerin ve diğer kullanıcıların karar vermesine yardımcı olur.\n\n"
"Önemli: TSRS raporları, finansal tablolarla AYNI raporlama dönemini kapsar ve birlikte sunulur.")

# 8. TSRS 1 ve TSRS 2 Yapısı
content("TSRS 1 ve TSRS 2 — Standart Yapıları",
"TSRS 1 — Sürdürülebilirlikle İlgili Finansal Bilgilerin Açıklanmasına İlişkin Genel Hükümler\n"
"• 86 paragraf (madde) + 5 Ek (A: Terimler, B: Rehber, C: Kaynaklar, D: Niteliksel Özellikler, E: Geçiş)\n"
"• TÜM sürdürülebilirlik konularını kapsar (iklim, su, biyoçeşitlilik, sosyal vb.)\n\n"
"TSRS 2 — İklimle İlgili Açıklamalar\n"
"• 37 paragraf (madde) + 3 Ek (A: Terimler, B: Uygulama Rehberi, C: Geçiş)\n"
"• Sadece İKLİM konusuna odaklanır\n"
"• TSRS 1'in genel çerçevesini iklim özelinde detaylandırır\n\n"
"İki standart birlikte uygulanır: TSRS 1 genel kuralları belirler, TSRS 2 iklim için özel gereklilikleri tanımlar.")

# KAYDET
prs.save('Modul_1_Genel_Cerceve.pptx')
print(f"Parça 1 tamamlandı. Toplam slayt: {len(prs.slides)}")
