from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import os, pickle

# Renk paleti
DARK_BLUE = RGBColor(0x1B, 0x3A, 0x4B)
MID_BLUE = RGBColor(0x2C, 0x5F, 0x7C)
LIGHT_BLUE = RGBColor(0xD9, 0xE8, 0xF0)
ACCENT_GREEN = RGBColor(0x4C, 0xAF, 0x50)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
DARK_TEXT = RGBColor(0x33, 0x33, 0x33)
GRAY = RGBColor(0x66, 0x66, 0x66)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

def add_bg(slide, color=WHITE):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_footer(slide):
    left = Inches(0.5)
    top = Inches(7.0)
    txBox = slide.shapes.add_textbox(left, top, Inches(12), Inches(0.4))
    tf = txBox.text_frame
    p = tf.paragraphs[0]
    p.text = "TSRS Modül 1: Genel Çerçeve ve Kapsam"
    p.font.size = Pt(9)
    p.font.color.rgb = GRAY
    p.font.italic = True

def add_title_slide(title, subtitle=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, DARK_BLUE)
    # Başlık
    txBox = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(11), Inches(2))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    if subtitle:
        p2 = tf.add_paragraph()
        p2.text = subtitle
        p2.font.size = Pt(20)
        p2.font.color.rgb = LIGHT_BLUE
        p2.alignment = PP_ALIGN.CENTER
        p2.space_before = Pt(20)
    return slide

def add_section_divider(title):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, MID_BLUE)
    txBox = slide.shapes.add_textbox(Inches(1), Inches(2.8), Inches(11), Inches(2))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    add_footer(slide)
    return slide

def add_content_slide(title, body_text, source=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, WHITE)
    # Üst şerit
    shape = slide.shapes.add_shape(1, Inches(0), Inches(0), prs.slide_width, Inches(1.1))
    shape.fill.solid()
    shape.fill.fore_color.rgb = DARK_BLUE
    shape.line.fill.background()
    # Başlık
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.15), Inches(12), Inches(0.8))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = WHITE
    # İçerik
    txBox2 = slide.shapes.add_textbox(Inches(0.7), Inches(1.4), Inches(11.5), Inches(5.2))
    tf2 = txBox2.text_frame
    tf2.word_wrap = True
    p2 = tf2.paragraphs[0]
    p2.text = body_text
    p2.font.size = Pt(16)
    p2.font.color.rgb = DARK_TEXT
    p2.line_spacing = Pt(24)
    # Kaynak notu
    if source:
        p3 = tf2.add_paragraph()
        p3.text = source
        p3.font.size = Pt(11)
        p3.font.color.rgb = GRAY
        p3.font.italic = True
        p3.space_before = Pt(20)
    add_footer(slide)
    return slide

def add_article_slide(madde_no, text, standart="TSRS 1"):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, WHITE)
    # Üst şerit
    shape = slide.shapes.add_shape(1, Inches(0), Inches(0), prs.slide_width, Inches(1.1))
    shape.fill.solid()
    shape.fill.fore_color.rgb = DARK_BLUE
    shape.line.fill.background()
    # Başlık
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.15), Inches(12), Inches(0.8))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = f"{standart} — {madde_no}"
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = WHITE
    # Standart etiketi
    tag_left = Inches(11.5)
    tag = slide.shapes.add_shape(1, tag_left, Inches(0.2), Inches(1.5), Inches(0.6))
    tag.fill.solid()
    tag.fill.fore_color.rgb = ACCENT_GREEN if standart == "TSRS 1" else RGBColor(0xF4, 0x43, 0x36)
    tag.line.fill.background()
    tag_tf = tag.text_frame
    tag_tf.paragraphs[0].text = standart
    tag_tf.paragraphs[0].font.size = Pt(14)
    tag_tf.paragraphs[0].font.bold = True
    tag_tf.paragraphs[0].font.color.rgb = WHITE
    tag_tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    # Mevzuat kutusu
    box = slide.shapes.add_shape(1, Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.5))
    box.fill.solid()
    box.fill.fore_color.rgb = RGBColor(0xF5, 0xF5, 0xF5)
    box.line.color.rgb = RGBColor(0xDD, 0xDD, 0xDD)
    btf = box.text_frame
    btf.word_wrap = True
    btf.margin_left = Inches(0.3)
    btf.margin_top = Inches(0.2)
    bp = btf.paragraphs[0]
    bp.text = text.strip()
    bp.font.size = Pt(15)
    bp.font.color.rgb = DARK_TEXT
    bp.line_spacing = Pt(23)
    add_footer(slide)
    return slide

def add_image_slide(title, img_path, caption=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(slide, WHITE)
    shape = slide.shapes.add_shape(1, Inches(0), Inches(0), prs.slide_width, Inches(1.1))
    shape.fill.solid()
    shape.fill.fore_color.rgb = DARK_BLUE
    shape.line.fill.background()
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.15), Inches(12), Inches(0.8))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(24)
    p.font.bold = True
    p.font.color.rgb = WHITE
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.8), Inches(1.3), Inches(11.5), Inches(5.5))
    if caption:
        txBox2 = slide.shapes.add_textbox(Inches(0.8), Inches(6.9), Inches(11), Inches(0.4))
        tf2 = txBox2.text_frame
        p2 = tf2.paragraphs[0]
        p2.text = caption
        p2.font.size = Pt(10)
        p2.font.color.rgb = GRAY
        p2.font.italic = True
    add_footer(slide)
    return slide

# Kaydet
prs.save('Modul_1_Genel_Cerceve.pptx')
print("Ana yapı hazır. Modul_1_Genel_Cerceve.pptx kaydedildi.")
