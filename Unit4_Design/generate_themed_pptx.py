"""
Dark-themed PPTX Generator.
Builds a professional presentation from scratch with dark backgrounds,
styled text boxes, accent colors, and proper font sizing.
"""
import argparse
import json
import sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

# ── Theme Colors ──
BG_DARK      = RGBColor(0x1A, 0x1A, 0x2E)   # slide background
BG_ACCENT    = RGBColor(0x16, 0x21, 0x3E)   # subtle card bg
TITLE_BG     = RGBColor(0xE8, 0x45, 0x60)   # red-pink accent bar for title
TITLE_TEXT    = RGBColor(0xFF, 0xFF, 0xFF)   # white
HEADING_TEXT  = RGBColor(0xE8, 0x45, 0x60)   # accent color for headings
BODY_TEXT     = RGBColor(0xDD, 0xDD, 0xDD)   # light gray
BULLET_TEXT   = RGBColor(0xAA, 0xBB, 0xCC)   # muted blue-gray sub-bullets
MUTED_TEXT    = RGBColor(0x88, 0x88, 0x99)   # footnotes
ACCENT_LINE   = RGBColor(0x00, 0xD2, 0xFF)  # cyan accent
FONT = "Segoe UI"

# ── Slide dimensions (standard 10x7.5) ──
SLIDE_W = Inches(10)
SLIDE_H = Inches(7.5)


def set_slide_bg(slide, color):
    """Set solid background color for a slide."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_textbox(slide, left, top, width, height, text, font_size=Pt(14),
                font_color=BODY_TEXT, bold=False, alignment=PP_ALIGN.LEFT,
                font_name=FONT):
    """Add a single styled text box."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.alignment = alignment
    for run in p.runs:
        run.font.size = font_size
        run.font.color.rgb = font_color
        run.font.bold = bold
        run.font.name = font_name
    return txBox


def add_accent_bar(slide, left, top, width, height, color=TITLE_BG):
    """Add a colored rectangle accent bar."""
    shape = slide.shapes.add_shape(
        1, left, top, width, height  # MSO_SHAPE.RECTANGLE = 1
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def add_content_paragraphs(tf, content_list):
    """Add content as paragraphs with auto-detection of levels."""
    for i, item in enumerate(content_list):
        if i == 0:
            para = tf.paragraphs[0]
        else:
            para = tf.add_paragraph()

        stripped = item.lstrip()
        leading = len(item) - len(stripped)

        # Empty line = spacer
        if stripped == '':
            para.text = ''
            para.space_after = Pt(6)
            continue

        # Determine level
        if leading >= 3:
            # Sub-bullet
            para.text = stripped
            para.level = 1
            para.space_after = Pt(4)
            para.space_before = Pt(2)
            for run in para.runs:
                run.font.size = Pt(16)
                run.font.color.rgb = BULLET_TEXT
                run.font.name = FONT
        else:
            # Main point
            para.text = stripped
            para.level = 0
            para.space_after = Pt(5)
            para.space_before = Pt(2)

            # Check if it looks like a section heading (ends with ':')
            is_heading = stripped.endswith(':') and len(stripped) < 60
            for run in para.runs:
                if is_heading:
                    run.font.size = Pt(20)
                    run.font.color.rgb = HEADING_TEXT
                    run.font.bold = True
                else:
                    run.font.size = Pt(18)
                    run.font.color.rgb = BODY_TEXT
                    run.font.bold = False
                run.font.name = FONT


def build_title_slide(prs, title, subtitle):
    """Build a styled title slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank layout
    set_slide_bg(slide, BG_DARK)

    # Accent bar at top
    add_accent_bar(slide, Inches(0), Inches(0), SLIDE_W, Inches(0.06), ACCENT_LINE)

    # Large accent bar left side
    add_accent_bar(slide, Inches(0), Inches(2.5), Inches(0.12), Inches(2.5), TITLE_BG)

    # Title
    add_textbox(slide, Inches(0.8), Inches(2.2), Inches(8.5), Inches(1.2),
                title, font_size=Pt(36), font_color=TITLE_TEXT, bold=True,
                alignment=PP_ALIGN.LEFT)

    # Accent line below title
    add_accent_bar(slide, Inches(0.8), Inches(3.4), Inches(3), Inches(0.04), TITLE_BG)

    # Subtitle
    if subtitle:
        lines = subtitle.split('\n')
        y = Inches(3.7)
        for line in lines:
            add_textbox(slide, Inches(0.8), y, Inches(8), Inches(0.45),
                        line, font_size=Pt(16), font_color=MUTED_TEXT)
            y += Inches(0.4)

    # Bottom bar
    add_accent_bar(slide, Inches(0), Inches(7.35), SLIDE_W, Inches(0.06), ACCENT_LINE)


def build_content_slide(prs, slide_title, content):
    """Build a styled content slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank layout
    set_slide_bg(slide, BG_DARK)

    # Top accent bar
    add_accent_bar(slide, Inches(0), Inches(0), SLIDE_W, Inches(0.04), ACCENT_LINE)

    # Title bar background
    add_accent_bar(slide, Inches(0), Inches(0.04), SLIDE_W, Inches(0.85), BG_ACCENT)

    # Left accent mark
    add_accent_bar(slide, Inches(0), Inches(0.04), Inches(0.08), Inches(0.85), TITLE_BG)

    # Title text
    add_textbox(slide, Inches(0.5), Inches(0.15), Inches(9), Inches(0.7),
                slide_title, font_size=Pt(28), font_color=TITLE_TEXT, bold=True)

    # Content area — expanded to fill most of slide
    content_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(1.1), Inches(9), Inches(6.1)
    )
    tf = content_box.text_frame
    tf.word_wrap = True

    if isinstance(content, str):
        tf.text = content
        for run in tf.paragraphs[0].runs:
            run.font.size = Pt(18)
            run.font.color.rgb = BODY_TEXT
            run.font.name = FONT
    elif isinstance(content, list):
        add_content_paragraphs(tf, content)

    # Bottom line
    add_accent_bar(slide, Inches(0), Inches(7.38), SLIDE_W, Inches(0.03), ACCENT_LINE)

    # Slide number area (subtle)
    # (PowerPoint will auto number if enabled)


def build_thank_you_slide(prs, content):
    """Build a styled thank-you/closing slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, BG_DARK)

    # Accent bars
    add_accent_bar(slide, Inches(0), Inches(0), SLIDE_W, Inches(0.06), ACCENT_LINE)
    add_accent_bar(slide, Inches(0), Inches(7.35), SLIDE_W, Inches(0.06), ACCENT_LINE)

    # "Thank You!" large text
    add_textbox(slide, Inches(1), Inches(2), Inches(8), Inches(1.2),
                "Thank You!", font_size=Pt(44), font_color=TITLE_TEXT, bold=True,
                alignment=PP_ALIGN.CENTER)

    # Accent line
    add_accent_bar(slide, Inches(3.5), Inches(3.2), Inches(3), Inches(0.04), TITLE_BG)

    # Sub-content
    if isinstance(content, list):
        y = Inches(3.6)
        for item in content:
            if item.strip() == '' or item.strip().lower().startswith('thank'):
                continue
            add_textbox(slide, Inches(1), y, Inches(8), Inches(0.45),
                        item, font_size=Pt(16), font_color=MUTED_TEXT,
                        alignment=PP_ALIGN.CENTER)
            y += Inches(0.45)


def create_presentation(input_file, output_file):
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)

    prs = Presentation()
    prs.slide_width = int(SLIDE_W)
    prs.slide_height = int(SLIDE_H)

    # Title slide
    build_title_slide(prs, data.get('title', 'Untitled'), data.get('subtitle', ''))

    # Content slides
    slides_data = data.get('slides', [])
    for i, sd in enumerate(slides_data):
        title = sd.get('title', 'Slide')
        content = sd.get('content', [])

        # Last slide = thank you
        if i == len(slides_data) - 1 and 'thank' in title.lower():
            build_thank_you_slide(prs, content)
        else:
            build_content_slide(prs, title, content)

    prs.save(output_file)
    print(f"Successfully created: {output_file}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Generate dark-themed PPTX')
    parser.add_argument('--input', required=True, help='JSON input file')
    parser.add_argument('--output', required=True, help='Output PPTX path')
    args = parser.parse_args()
    create_presentation(args.input, args.output)
