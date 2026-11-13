import os
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls

PPTX_OUT = r"docs\curriculum\Chess_Curriculum_Comparison.pptx"
DIAG_DIR = r"docs\curriculum\diagrams"

def remove_shadow(shape):
    if hasattr(shape._element, 'spPr'):
        spPr = shape._element.spPr
        for child in list(spPr):
            if child.tag.endswith('effectLst'):
                spPr.remove(child)
        spPr.append(parse_xml(f'<a:effectLst {nsdecls("a")}/>'))

def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # Palette
    C_SLATE_DARK  = RGBColor(0x1E, 0x29, 0x3B)  # #1E293B
    C_NAVY_TEAL   = RGBColor(0x0F, 0x4C, 0x81)  # #0F4C81
    C_SKY_BLUE    = RGBColor(0x02, 0x84, 0xC7)  # #0284C7
    C_AMBER       = RGBColor(0xD9, 0x77, 0x06)  # #D97706
    C_GREEN       = RGBColor(0x16, 0x65, 0x34)  # #166534
    C_BODY        = RGBColor(0x1F, 0x29, 0x37)  # #1F2937
    C_MUTED       = RGBColor(0x47, 0x55, 0x69)  # #475569
    C_BORDER      = RGBColor(0xCB, 0xD5, 0xE1)  # #CBD5E1
    C_BG_LIGHT    = RGBColor(0xF8, 0xFA, 0xFC)  # #F8FAFC
    C_BG_SKY      = RGBColor(0xF0, 0xF9, 0xFF)  # #F0F9FF
    C_BG_AMBER    = RGBColor(0xFF, 0xFB, 0xEB)  # #FFFBEB
    C_BG_GREEN    = RGBColor(0xF0, 0xFD, 0xF4)  # #F0FDF4
    C_WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
    
    FONT_FAMILY = "Consolas"
    blank_layout = prs.slide_layouts[6]
    
    def add_header(slide, title, category="SOLO ADULT CHESS MASTERY BLUEPRINT"):
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.32), Inches(11.733), Inches(0.55))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        
        p0 = tf.paragraphs[0]
        p0.space_after = Pt(1)
        r0 = p0.add_run()
        r0.text = category.upper()
        r0.font.name = FONT_FAMILY
        r0.font.size = Pt(9.5)
        r0.font.bold = True
        r0.font.color.rgb = C_NAVY_TEAL
        
        p1 = tf.add_paragraph()
        p1.space_before = Pt(0)
        p1.space_after = Pt(0)
        r1 = p1.add_run()
        r1.text = title
        r1.font.name = FONT_FAMILY
        r1.font.size = Pt(17.5)
        r1.font.bold = True
        r1.font.color.rgb = C_SLATE_DARK
        
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.92), Inches(11.733), Inches(0.012))
        line.fill.solid()
        line.fill.fore_color.rgb = C_BORDER
        line.line.color.rgb = C_BORDER
        line.line.width = Pt(0.5)
        remove_shadow(line)

    def add_footer(slide, current_slide, total_slides=16):
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(7.08), Inches(11.733), Inches(0.28))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        
        r1 = p.add_run()
        r1.text = "Complete 10-Book Artur Yusupov Training System  |  Solo Self-Study Manual  |  1350 to 2100+ Elo"
        r1.font.name = FONT_FAMILY
        r1.font.size = Pt(8.5)
        r1.font.color.rgb = C_MUTED
        
        tb_num = slide.shapes.add_textbox(Inches(10.5), Inches(7.08), Inches(2.0), Inches(0.28))
        tf_num = tb_num.text_frame
        p_num = tf_num.paragraphs[0]
        p_num.alignment = PP_ALIGN.RIGHT
        r_num = p_num.add_run()
        r_num.text = f"Slide {current_slide:02d} / {total_slides:02d}"
        r_num.font.name = FONT_FAMILY
        r_num.font.size = Pt(8.5)
        r_num.font.bold = True
        r_num.font.color.rgb = C_MUTED

    def add_card_content(slide, left, top, width, height, title, items, title_color=C_SLATE_DARK, bg_color=C_BG_LIGHT, border_color=C_BORDER, font_size=9.0, lead_size=9.5):
        card = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1.0)
        remove_shadow(card)
        
        inner_pad_x = Inches(0.22)
        inner_pad_y = Inches(0.14)
        tb = slide.shapes.add_textbox(left + inner_pad_x, top + inner_pad_y, width - 2 * inner_pad_x, height - 2 * inner_pad_y)
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        
        if title:
            p_title = tf.paragraphs[0]
            p_title.space_before = Pt(0)
            p_title.space_after = Pt(4)
            r_title = p_title.add_run()
            r_title.text = title
            r_title.font.name = FONT_FAMILY
            r_title.font.size = Pt(10.5)
            r_title.font.bold = True
            r_title.font.color.rgb = title_color

        for i, item in enumerate(items):
            p = tf.add_paragraph() if (title or i > 0) else tf.paragraphs[0]
            p.space_before = Pt(1)
            p.space_after = Pt(2)
            p.line_spacing = 1.15
            
            if isinstance(item, tuple):
                lead, text = item
                r_lead = p.add_run()
                r_lead.text = lead + ": "
                r_lead.font.name = FONT_FAMILY
                r_lead.font.size = Pt(lead_size)
                r_lead.font.bold = True
                r_lead.font.color.rgb = C_BODY
                
                r_text = p.add_run()
                r_text.text = text
                r_text.font.name = FONT_FAMILY
                r_text.font.size = Pt(font_size)
                r_text.font.color.rgb = C_BODY
            else:
                r_text = p.add_run()
                r_text.text = item
                r_text.font.name = FONT_FAMILY
                r_text.font.size = Pt(font_size)
                r_text.font.color.rgb = C_BODY

    def add_fitted_diagram(slide, filename, left, top, width, height, title=None):
        card = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = C_WHITE
        card.line.color.rgb = C_BORDER
        card.line.width = Pt(1.0)
        remove_shadow(card)
        
        y_offset = Inches(0.12)
        if title:
            tb = slide.shapes.add_textbox(left + Inches(0.2), top + Inches(0.12), width - Inches(0.4), Inches(0.35))
            tf = tb.text_frame
            tf.word_wrap = True
            tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
            p = tf.paragraphs[0]
            r = p.add_run()
            r.text = title
            r.font.name = FONT_FAMILY
            r.font.size = Pt(9.5)
            r.font.bold = True
            r.font.color.rgb = C_NAVY_TEAL
            y_offset = Inches(0.42)
            
        img_path = os.path.join(DIAG_DIR, filename)
        if os.path.exists(img_path):
            with Image.open(img_path) as img:
                img_w, img_h = img.size
                ar = img_w / img_h
                
            avail_w = width - Inches(0.3)
            avail_h = height - y_offset - Inches(0.15)
            
            if avail_w / avail_h > ar:
                pic_h = avail_h
                pic_w = pic_h * ar
            else:
                pic_w = avail_w
                pic_h = pic_w / ar
                
            pic_left = left + (width - pic_w) / 2
            pic_top = top + y_offset + (avail_h - pic_h) / 2
            pic = slide.shapes.add_picture(img_path, pic_left, pic_top, pic_w, pic_h)
            remove_shadow(pic)

    CONTENT_TOP = Inches(1.08)
    CONTENT_HEIGHT = Inches(5.80)

    # =========================================================================
    # SLIDE 1: Title Slide
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = C_SLATE_DARK
    bg1.line.fill.background()
    remove_shadow(bg1)
    
    tb1 = s1.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.333), Inches(2.2))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    
    p0 = tf1.paragraphs[0]
    r0 = p0.add_run()
    r0.text = "SOLO ADULT CHESS MASTERY BLUEPRINT"
    r0.font.name = FONT_FAMILY
    r0.font.size = Pt(13)
    r0.font.bold = True
    r0.font.color.rgb = RGBColor(0x38, 0xBD, 0xF8)
    
    p1 = tf1.add_paragraph()
    p1.space_before = Pt(8)
    r1 = p1.add_run()
    r1.text = "The Complete 10-Book Artur Yusupov Training System"
    r1.font.name = FONT_FAMILY
    r1.font.size = Pt(25)
    r1.font.bold = True
    r1.font.color.rgb = C_WHITE
    
    p2 = tf1.add_paragraph()
    p2.space_before = Pt(6)
    r2 = p2.add_run()
    r2.text = "A Comprehensive Self-Study Execution Manual (1350 Elo Base to 2100+ Master Horizon)"
    r2.font.name = FONT_FAMILY
    r2.font.size = Pt(12)
    r2.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)
    
    cards_meta = [
        ("SOLO ADULT FOCUS", "Self-Study System", "Engineered for solo adult improvers without a coach."),
        ("10-VOLUME SCOPE", "Orange, Blue & Green", "216 instructional chapters, 2,592 test positions."),
        ("CRITICAL SHIELD", "Phase 1 Bridge (M1-4)", "Prepares 1350 Elo base to eliminate early failure."),
        ("TARGET HORIZON", "2100+ FIDE Strength", "24 months disciplined physical board study.")
    ]
    card_w = Inches(2.68)
    card_h = Inches(1.8)
    card_y = Inches(4.3)
    gap = Inches(0.20)
    start_x = Inches(1.0)
    
    for i, (tag, val, desc) in enumerate(cards_meta):
        x = start_x + i * (card_w + gap)
        sc = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, card_y, card_w, card_h)
        sc.fill.solid()
        sc.fill.fore_color.rgb = RGBColor(0x0F, 0x17, 0x2A)
        sc.line.color.rgb = RGBColor(0x33, 0x41, 0x55)
        sc.line.width = Pt(1.0)
        remove_shadow(sc)
        
        stb = s1.shapes.add_textbox(x + Inches(0.15), card_y + Inches(0.15), card_w - Inches(0.3), card_h - Inches(0.3))
        stf = stb.text_frame
        stf.word_wrap = True
        
        sp0 = stf.paragraphs[0]
        sr0 = sp0.add_run()
        sr0.text = tag
        sr0.font.name = FONT_FAMILY
        sr0.font.size = Pt(8.5)
        sr0.font.bold = True
        sr0.font.color.rgb = RGBColor(0x38, 0xBD, 0xF8)
        
        sp1 = stf.add_paragraph()
        sp1.space_before = Pt(4)
        sr1 = sp1.add_run()
        sr1.text = val
        sr1.font.name = FONT_FAMILY
        sr1.font.size = Pt(10.5)
        sr1.font.bold = True
        sr1.font.color.rgb = C_WHITE
        
        sp2 = stf.add_paragraph()
        sp2.space_before = Pt(4)
        sr2 = sp2.add_run()
        sr2.text = desc
        sr2.font.name = FONT_FAMILY
        sr2.font.size = Pt(8.5)
        sr2.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)

    # =========================================================================
    # SLIDE 2: Technical Foundation & Active-Learning Environment
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Active-Learning Workflow & Technical Infrastructure", "01 | TECHNICAL FOUNDATION")
    add_footer(s2, 2)
    
    col_w = Inches(5.65)
    c_h = Inches(1.82)
    gap_y = Inches(0.16)
    
    add_card_content(s2, Inches(0.8), CONTENT_TOP, col_w, c_h,
                     "Strict Physical Board Discipline",
                     [("Staunton Board", "Full-sized wooden board (#5/#6) for all primary solving."),
                      ("No-Touch Rule", "Calculate lines to completion; write moves before touching."),
                      ("Visualization", "Builds classical OTB stamina; stops 2D screen clicking habits.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)
                     
    add_card_content(s2, Inches(0.8), CONTENT_TOP + c_h + gap_y, col_w, c_h,
                     "ChessBase 5-Database Architecture",
                     [("My_Games.cbh", "Personal Rapid & classical games with human post-mortems."),
                      ("Repertoire.cbh", "Frozen opening trees for Queen's Gambit, Caro-Kann, Slav."),
                      ("Missed_Tactics.cbh", "Blunders harvested for automated spaced-repetition loops."),
                      ("Retests.cbh", "Quarantined failed exam chapters (mandatory 7-day lockout).")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)
                     
    add_card_content(s2, Inches(0.8), CONTENT_TOP + (c_h + gap_y) * 2, col_w, c_h,
                     "Classical Opening Triad (6-8 Move MVTs)",
                     [("White (QG 1.d4 d5 2.c4)", "Central space control & deep positional education."),
                      ("Black (Caro 1.e4 c6)", "Solid pawn structure, predictable pawn breaks (...c5)."),
                      ("Black (Slav 1.d4 d5)", "Harmonizes with Caro-Kann spine; active piece play.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)
                     
    add_fitted_diagram(s2, "diag_baseline.png", Inches(6.75), CONTENT_TOP, Inches(5.78), CONTENT_HEIGHT,
                       "System Workflow: Board <-> ChessBase <-> Opening Triad")

    # =========================================================================
    # SLIDE 3: The Artur Yusupov Training Philosophy
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "The Soviet Diagnostic Philosophy: Why Yusupov Works", "02 | PEDAGOGICAL FOUNDATION")
    add_footer(s3, 3)
    
    add_card_content(s3, Inches(0.8), CONTENT_TOP, Inches(5.65), Inches(2.78),
                     "The Mark Dvoretsky Coaching Lineage",
                     [("Diagnostic Science", "Treats chess improvement as an exact diagnostic discipline."),
                      ("Master Integrity", "Written exam gates eliminate amateur hand-waving ('I saw that idea')."),
                      ("Opponent Refutations", "Zero credit is awarded if opponent's best defense is missed."),
                      ("Holistic Integration", "Tactics, positional play, and endings intertwined across each book.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s3, Inches(0.8), CONTENT_TOP + Inches(2.96), Inches(5.65), Inches(2.84),
                     "Eliminating the Self-Study Guessing Trap",
                     [("Screen Habit Cure", "Solves the fatal amateur addiction to casual online puzzle clicking."),
                      ("Written Variations", "Forces player to formulate multi-move written calculations."),
                      ("Patience & Stamina", "Builds psychological grit needed for grueling 4-hour OTB games."),
                      ("Absolute Truth", "Scores provide an unvarnished mirror of true playing strength.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s3, Inches(6.75), CONTENT_TOP, Inches(5.78), Inches(2.78),
                     "Why Solo Adults Need a Single Syllabus",
                     [("Unified Voice", "One grandmaster syllabus from 1500 to 2200+ Elo; no conflicting advice."),
                      ("Zero Blind Spots", "No cherry-picking favorite topics; every deficiency is exposed."),
                      ("Decision Clarity", "Completely removes 'what book should I read next?' decision fatigue."),
                      ("Progressive Scaffolding", "Concepts build systematically across 10 structured volumes.")],
                     title_color=C_AMBER, bg_color=C_BG_AMBER, border_color=RGBColor(0xFD, 0xBA, 0x74))

    add_card_content(s3, Inches(6.75), CONTENT_TOP + Inches(2.96), Inches(5.78), Inches(2.84),
                     "The Ultimate Master Benchmark",
                     [("Proven History", "Used by grandmasters and elite academies worldwide for decades."),
                      ("Intellectual Armor", "Immunizes players against tactical blindness and premature moves."),
                      ("Long-Term Value", "The books remain a lifetime master reference even beyond 2100 Elo."),
                      ("Selected Primary Path", "The definitive master syllabus for deep, permanent competence.")],
                     title_color=C_GREEN, bg_color=C_BG_GREEN, border_color=RGBColor(0x86, 0xEF, 0xAC))

    # =========================================================================
    # SLIDE 4: The 10-Volume Scope & 3 Progression Tiers
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "The 10-Volume Scope: 216 Chapters / 2,592 Positions", "03 | SYLLABUS ARCHITECTURE")
    add_footer(s4, 4)
    
    add_card_content(s4, Inches(0.8), CONTENT_TOP, Inches(5.65), Inches(2.78),
                     "10-Volume Total Architecture",
                     [("Complete Course", "10 award-winning volumes authored by GM Artur Yusupov."),
                      ("Chapter Count", "216 instructional chapters with deeply annotated master examples."),
                      ("Exercise Volume", "2,592 test positions solved on the physical wooden board."),
                      ("Pacing", "24-month roadmap with an average pace of ~1.5 to 2 weeks per chapter.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s4, Inches(0.8), CONTENT_TOP + Inches(2.96), Inches(5.65), Inches(2.84),
                     "The Diagnostic Scoring Standard",
                     [("12-Problem Exams", "Every chapter concludes with a strict 12-problem written test."),
                      ("Point Rubric", "Scored out of 20 points with strict penalty for missed defenses."),
                      ("Passing Threshold", "Score >= 10/20 required to advance; score < 10 triggers quarantine."),
                      ("Final Exams", "Revision & Exam volumes synthesize and test all tier concepts.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s4, Inches(6.75), CONTENT_TOP, Inches(5.78), Inches(2.78),
                     "Tier 1: Fundamentals (Orange Series | Books 1–4)",
                     [("Books", "Build Up 1, Boost 1, Evolution 1, Revision & Exam 1 (96 Ch, 1,152 pos)."),
                      ("Target Strength", "1650-1950 Online / 1600-1700 FIDE."),
                      ("Core Focus", "Eliminating 1-2 move tactical defects; basic pawn endgames."),
                      ("Timeline", "Months 5 to 12 (preceded by the 4-month Bridge).")],
                     title_color=C_AMBER, bg_color=C_BG_AMBER, border_color=RGBColor(0xFD, 0xBA, 0x74))

    add_card_content(s4, Inches(6.75), CONTENT_TOP + Inches(2.96), Inches(5.78), Inches(2.84),
                     "Tiers 2 & 3: Beyond Basics & Mastery (Blue & Green)",
                     [("Tier 2 Blue (M13-18)", "Books 5-7 (72 Ch, 864 pos) + Silman Reassess -> 1850-1950 FIDE."),
                      ("Tier 3 Green (M19-24+)", "Books 8-10 (72 Ch, 864 pos) -> 2100-2200+ FIDE master level."),
                      ("Key Skills", "Grandmaster prophylaxis, dynamic imbalances, complex conversions."),
                      ("Competition", "Transition from online Rapid to classical FIDE OTB tournaments.")],
                     title_color=C_GREEN, bg_color=C_BG_GREEN, border_color=RGBColor(0x86, 0xEF, 0xAC))

    # =========================================================================
    # SLIDE 5: Phase 1 — The Mandatory 4-Month Bridge
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Phase 1: The 4-Month Bridge (1350 -> 1550+ Elo)", "04 | PHASE 1: THE BRIDGE")
    add_footer(s5, 5)
    
    add_card_content(s5, Inches(0.8), CONTENT_TOP, Inches(5.65), Inches(2.78),
                     "Why the Bridge is Critical for 1350 Elo",
                     [("The 'Orange Shock'", "Yusupov Orange is labeled 'Fundamentals' but requires 1500+ FIDE strength."),
                      ("Failure Prevention", "Raw entry at 1350 yields 4/20 scores and 75% solo dropout within 3 weeks."),
                      ("Prerequisite Vocabulary", "Constructs basic tactical motifs before facing Yusupov's defense tests."),
                      ("Habit Formation", "Establishes daily wooden-board solving routine with zero pressure.")],
                     title_color=C_AMBER, bg_color=C_BG_AMBER, border_color=RGBColor(0xFD, 0xBA, 0x74))

    add_card_content(s5, Inches(0.8), CONTENT_TOP + Inches(2.96), Inches(5.65), Inches(2.84),
                     "Month 1: Tactical Motifs & Repertoire Lock",
                     [("Core Literature", "Peter Giannatos, 'Everyone's First Chess Workbook' (Chapters 1-8)."),
                      ("Motifs Mastered", "Pins, forks, double attacks, skewers, basic mating nets."),
                      ("Opening Action", "Input and lock Queen's Gambit, Caro-Kann, and Slav trees in CBH."),
                      ("Daily Solving", "Solve 15-20 workbook positions daily on the wooden board.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s5, Inches(6.75), CONTENT_TOP, Inches(5.78), Inches(2.78),
                     "Month 2: Game Flow & Basic Endgames",
                     [("Workbook Progress", "Giannatos (Chapters 9-16: discovered attacks, deflection, attraction)."),
                      ("Game Flow Replay", "Chernev 'Logical Chess' (Games 1-12 via ChessBase Replay Training)."),
                      ("Endgame Core", "Jeremy Silman 'Complete Endgame Course' (Part 2: Class E)."),
                      ("Methodology", "Guess master moves on wooden board before checking book commentary.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s5, Inches(6.75), CONTENT_TOP + Inches(2.96), Inches(5.78), Inches(2.84),
                     "Month 3: Dynamic Calculation & Intermediate Endings",
                     [("Workbook Progress", "Giannatos (Chapters 17-23: clearance sacrifices, promotion breakthroughs)."),
                      ("Master Games", "Chernev 'Logical Chess' (Games 13-25: kingside attacking plans)."),
                      ("Endgame Core", "Silman (Part 3: Class D: King & Pawn opposition, triangulation, key squares)."),
                      ("Rapid Play", "Play 1x 15+10 tournament game every other day (Opening Triad only).")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    # =========================================================================
    # SLIDE 6: Phase 1 Diagnostic Gate & Readiness Verification
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Phase 1 Diagnostic Gate: Verifying Yusupov Readiness", "04 | PHASE 1: THE BRIDGE")
    add_footer(s6, 6)
    
    add_card_content(s6, Inches(0.8), CONTENT_TOP, Inches(5.65), Inches(2.78),
                     "Month 4 Consolidation & Missed Tactics",
                     [("Master Games Finish", "Chernev 'Logical Chess' (Games 26-33: positional master plans)."),
                      ("Error Re-solving", "Woodpecker cycle of all personal blunders in 'My_Missed_Tactics.cbh'."),
                      ("Accuracy Threshold", "Must achieve >= 90% solving accuracy across personal error pool."),
                      ("Endgame Audit", "Review Silman Class E & D key positions against Stockfish Level 6.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s6, Inches(0.8), CONTENT_TOP + Inches(2.96), Inches(5.65), Inches(2.84),
                     "The Yusupov Diagnostic Gate Test",
                     [("Diagnostic Exam", "Set up Chapter 1 of 'Build Up Your Chess 1' under 60-min timer."),
                      ("Strict Conditions", "Physical wooden board, no touching pieces, write candidate moves."),
                      ("Passing Score", "Must score >= 10/20 points using strict Soviet grading rubric."),
                      ("Unlocking Tier 1", "Passing proves 1550+ calculation strength and unlocks Orange Book 1.")],
                     title_color=C_GREEN, bg_color=C_BG_GREEN, border_color=RGBColor(0x86, 0xEF, 0xAC))

    add_card_content(s6, Inches(6.75), CONTENT_TOP, Inches(5.78), Inches(2.78),
                     "The Cognitive Shift: Screen Clicking to Board Discipline",
                     [("2D to 3D Transfer", "Screen puzzle solvers fail OTB due to visual distortion; board fixes this."),
                      ("Effortful Calculation", "Replaces 5-second tactical guessing with structured candidate move trees."),
                      ("Written Accountability", "Writing down candidate lines exposes calculation laziness immediately."),
                      ("Defensive Vigilance", "Trains the brain to always ask: 'What is opponent's best reply?'")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_SKY, border_color=RGBColor(0xBA, 0xE6, 0xFD))

    add_card_content(s6, Inches(6.75), CONTENT_TOP + Inches(2.96), Inches(5.78), Inches(2.84),
                     "Remediation Protocol if Gate is Failed",
                     [("No Demoralization", "A score < 10 is valuable diagnostic data, not personal failure."),
                      ("Remediation Action", "Spend 2 additional weeks re-solving Giannatos Chapters 10-23."),
                      ("Retest Gate", "Take Chapter 2 of Build Up 1 after 14 days under identical exam rules."),
                      ("Guaranteed Safety", "Never enter Orange Book 1 until the diagnostic gate is cleared.")],
                     title_color=C_AMBER, bg_color=C_BG_AMBER, border_color=RGBColor(0xFD, 0xBA, 0x74))

    # =========================================================================
    # SLIDE 7: The 24-Month Master Progression Roadmap
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "The 24-Month Master Progression Roadmap", "05 | 24-MONTH ROADMAP")
    add_footer(s7, 7)
    
    card_h7 = Inches(1.82)
    add_card_content(s7, Inches(0.8), CONTENT_TOP, Inches(5.65), card_h7,
                     "Phase 1: Tactical Bridge (Months 1-4 | 1350 -> 1550+)",
                     [("Prerequisites", "Giannatos Ch 1-23, Chernev Games 1-33, Silman Endgames Class E/D."),
                      ("Diagnostic Gate", "Score >= 10/20 on Build Up 1 Ch 1; Missed Tactics >= 90% accuracy."),
                      ("Outcome", "Builds tactical armor and establishes daily physical board routine.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s7, Inches(0.8), CONTENT_TOP + card_h7 + Inches(0.16), Inches(5.65), card_h7,
                     "Phase 2: Tier 1 Fundamentals / Orange (Months 5-12)",
                     [("Books 1-4", "Build Up 1, Boost 1, Evolution 1, Revision & Exam 1 (96 Ch, 1,152 pos)."),
                      ("Target Rating", "1650-1950 Online / 1600-1700 FIDE."),
                      ("Core Focus", "Eliminating 1-2 move tactical defects; basic pawn endgames.")],
                     title_color=C_AMBER, bg_color=C_BG_AMBER, border_color=RGBColor(0xFD, 0xBA, 0x74))

    add_card_content(s7, Inches(0.8), CONTENT_TOP + (card_h7 + Inches(0.16)) * 2, Inches(5.65), card_h7,
                     "Phases 3 & 4: Blue & Green Mastery (Months 13-24+)",
                     [("Tier 2 Blue (M13-18)", "Build Up 2, Boost 2, Evolution 2 (72 Ch, 864 pos) + Silman Reassess."),
                      ("Tier 3 Green (M19-24+)", "Build Up 3, Boost 3, Evolution 3 (72 Ch, 864 pos) -> 2100-2200+ FIDE."),
                      ("Outcome", "Master candidate move selection, Grandmaster prophylaxis, FIDE OTB.")],
                     title_color=C_GREEN, bg_color=C_BG_GREEN, border_color=RGBColor(0x86, 0xEF, 0xAC))

    add_fitted_diagram(s7, "diag_yusupov_phases.png", Inches(6.75), CONTENT_TOP, Inches(5.78), CONTENT_HEIGHT,
                       "24-Month Master Progression Roadmap (Bridge -> Orange -> Blue -> Green)")

    # =========================================================================
    # SLIDE 8: Tier 1 Deep Dive — Fundamentals (Orange Series)
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Tier 1: Fundamentals (Orange Series | Months 5–12)", "06 | TIER 1: FUNDAMENTALS")
    add_footer(s8, 8)
    
    card_w8 = Inches(3.72)
    gap8 = Inches(0.28)
    
    add_card_content(s8, Inches(0.8), CONTENT_TOP, card_w8, CONTENT_HEIGHT,
                     "Books 1 & 2: Build Up 1 & Boost 1",
                     [("Volume 1: Build Up 1", "24 chapters, 288 test positions. Foundational checkmating patterns, double attacks, opening principles, basic king and pawn endgames."),
                      ("Volume 2: Boost 1", "24 chapters, 288 test positions. Knight outposts, weak pawns, pawn breakthroughs, knight vs bishop endings, back-rank traps."),
                      ("Execution Rhythm", "Spend ~1.5 to 2 weeks per chapter. 30m physical lecture setup followed by 60m 12-problem written exam.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT, font_size=8.8, lead_size=9.2)

    add_card_content(s8, Inches(0.8) + card_w8 + gap8, CONTENT_TOP, card_w8, CONTENT_HEIGHT,
                     "Books 3 & 4: Evolution 1 & Revision 1",
                     [("Volume 3: Evolution 1", "24 chapters, 288 test positions. Combining tactical motifs, open files, development leads, rook endings, intermediate moves (Zwischenzug)."),
                      ("Volume 4: Revision & Exam 1", "24 chapters, 288 comprehensive diagnostic test positions. Synthesizes all Tier 1 concepts across multiple themes."),
                      ("Diagnostic Value", "Revision & Exam ruthlessly uncovers remaining blind spots before advancing to Tier 2.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT, font_size=8.8, lead_size=9.2)

    add_card_content(s8, Inches(0.8) + (card_w8 + gap8) * 2, CONTENT_TOP, card_w8, CONTENT_HEIGHT,
                     "Tier 1 Graduation & Milestones",
                     [("Total Exercise Volume", "96 instructional chapters cleared; exactly 1,152 master test positions solved on the wooden board."),
                      ("Target Rating", "1650-1950 Online Rapid / 1600-1700 FIDE classical tournament strength."),
                      ("Core Competencies", "Flawless basic endgames; candidate move discipline; zero one-move blunders."),
                      ("Readiness for Blue", "Clearing Revision & Exam 1 confirms readiness for Tier 2.")],
                     title_color=C_AMBER, bg_color=C_BG_AMBER, border_color=RGBColor(0xFD, 0xBA, 0x74), font_size=8.8, lead_size=9.2)

    # =========================================================================
    # SLIDE 9: Tiers 2 & 3 Deep Dive — Beyond Basics & Mastery
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Tiers 2 & 3: Beyond Basics & Mastery (Blue & Green)", "07 | TIERS 2 & 3: MASTERY")
    add_footer(s9, 9)
    
    col_w9 = Inches(5.65)
    card_h9 = Inches(5.80)
    
    add_card_content(s9, Inches(0.8), CONTENT_TOP, col_w9, card_h9,
                     "Tier 2: Beyond the Basics (Blue Series | Months 13–18)",
                     [("Volumes 5, 6 & 7", "Build Up Your Chess 2, Boost Your Chess 2, and Chess Evolution 2 (72 chapters, 864 test positions)."),
                      ("Target Rating", "2050-2150 Online Rapid / 1850-1950 FIDE Classical."),
                      ("Dynamic Calculation", "Deep multi-move combinations, initiative conversion, pawn structure transformations, exchange sacrifices."),
                      ("Positional Supplement", "Study Jeremy Silman's 'How to Reassess Your Chess (4th Ed)' in parallel to master imbalance evaluation."),
                      ("Theoretical Endgames", "Complex rook and pawn endgames, opposite-colored bishops, minor piece conversion."),
                      ("Graduation Standard", "Consistent pass rate (>= 10/20) on Blue series exams; performance rating >= 1900 in weekend tournaments.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT, font_size=8.8, lead_size=9.2)

    add_card_content(s9, Inches(6.75), CONTENT_TOP, Inches(5.78), card_h9,
                     "Tier 3: Mastery (Green Series | Months 19–24+)",
                     [("Volumes 8, 9 & 10", "Build Up Your Chess 3, Boost Your Chess 3, and Chess Evolution 3 (72 chapters, 864 test positions)."),
                      ("Target Rating", "2250-2400+ Online / 2100-2200+ FIDE Candidate Master level."),
                      ("Grandmaster Prophylaxis", "Mastery of prophylactic thinking ('what is my opponent's quiet plan?'), candidate move trees, deep calculation hygiene."),
                      ("Elite Endgame Play", "Microscopic advantage conversion, fortress defense, complex non-standard pawn and piece endings."),
                      ("Competitive Horizon", "Full transition to classical FIDE OTB tournament play; official master title pursuit."),
                      ("Lifelong Asset", "Completing all 10 books cements an unshakeable classical foundation possessed by fewer than 1% of chess players.")],
                     title_color=C_GREEN, bg_color=C_BG_GREEN, border_color=RGBColor(0x86, 0xEF, 0xAC), font_size=8.8, lead_size=9.2)

    # =========================================================================
    # SLIDE 10: The Standardized 4-Step Chapter Examination Protocol
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "The Standardized 4-Step Chapter Protocol", "08 | EXAMINATION PROTOCOL")
    add_footer(s10, 10)
    
    add_card_content(s10, Inches(0.8), CONTENT_TOP, Inches(5.65), CONTENT_HEIGHT,
                     "Standardized Chapter Execution Rules",
                     [("Step 1: 30-Minute Physical Board Lecture", "Set up every diagram position on Staunton board. Manually play out master games. Never scan casually from book."),
                      ("Step 2: 60-Minute 12-Problem Written Exam", "Set a 60-min countdown timer. Hands off pieces! Write complete candidate variations, key moves, and opponent defensive replies down."),
                      ("Step 3: Strict Soviet Grading Matrix", "Score against Yusupov's point table. Award ZERO points if opponent's best defensive reply was missed. Total score out of 20 points."),
                      ("Step 4: The 7-Day Quarantine Retest", "Score >= 10/20: Chapter passed; advance to next. Score < 10/20: FAILED. Quarantined in 'Yusupov_Retests.cbh' for exactly 7 days. Retest requires >= 16/20 to clear."),
                      ("Zero-Compromise Standard", "Enforces absolute intellectual honesty. Prevents the common amateur trap of 'I saw that move' after looking at the answer.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT, font_size=9.0, lead_size=9.5)

    add_fitted_diagram(s10, "diag_chapter_protocol.png", Inches(6.75), CONTENT_TOP, Inches(5.78), CONTENT_HEIGHT,
                       "Exam Workflow: Lecture -> Test -> Score -> Gate / Quarantine")

    # =========================================================================
    # SLIDE 11: Soviet Scoring Matrix & 7-Day Quarantine Retests
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Soviet Scoring Matrix & 7-Day Quarantine Retests", "08 | EXAMINATION PROTOCOL")
    add_footer(s11, 11)
    
    add_card_content(s11, Inches(0.8), CONTENT_TOP, Inches(5.65), Inches(2.78),
                     "Strict Point Allocation Matrix",
                     [("Total Score", "Each chapter test is evaluated out of exactly 20 points."),
                      ("Zero Defensive Credit", "If opponent's strongest defense was overlooked, award ZERO points regardless of whether move 1 was correct."),
                      ("Partial Credit Criteria", "Only awarded if sub-variations are explicitly noted in your written notebook lines."),
                      ("Pass Threshold", "A score of >= 10/20 points constitutes a pass; unlocks the subsequent chapter.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s11, Inches(0.8), CONTENT_TOP + Inches(2.96), Inches(5.65), Inches(2.84),
                     "Eliminating Amateur Self-Delusion",
                     [("Ink is the Truth", "If a move was not written down in ink before checking answers, it does not exist."),
                      ("No Hindsight Bias", "Stops the toxic habit of 'I knew that idea' or 'I would have played that.'"),
                      ("Objective Medical Mirror", "Scores provide an unvarnished diagnostic report of calculation health."),
                      ("Embrace Lower Scores", "An 8/20 highlights exact blind spots to remediate immediately.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s11, Inches(6.75), CONTENT_TOP, Inches(5.78), Inches(2.78),
                     "The 7-Day Quarantine Lockout Protocol",
                     [("Mandatory Lockout", "Failed chapters (< 10/20) must be logged into 'Yusupov_Retests.cbh' and quarantined for exactly 7 days."),
                      ("Zero Retest on Day 1", "Never re-test immediately; short-term visual memory creates fake comprehension."),
                      ("True Conceptual Retest", "After 7 days, memory fades; retesting evaluates genuine calculation ability."),
                      ("Clearance Standard", "Retesting quarantined chapters requires a higher standard: >= 16/20 points.")],
                     title_color=C_AMBER, bg_color=C_BG_AMBER, border_color=RGBColor(0xFD, 0xBA, 0x74))

    add_card_content(s11, Inches(6.75), CONTENT_TOP + Inches(2.96), Inches(5.78), Inches(2.84),
                     "Automating Retests in ChessBase",
                     [("Retests Database", "'Yusupov_Retests.cbh' tracks failed chapter numbers, dates, and scores."),
                      ("Weekly Review Day", "Thursday is dedicated to reviewing quarantined positions."),
                      ("Mastering Errors", "Every position failed in Yusupov eventually becomes an automatic reflex."),
                      ("Zero Leakage", "Guarantees no conceptual defect is permanently left unpatched.")],
                     title_color=C_GREEN, bg_color=C_BG_GREEN, border_color=RGBColor(0x86, 0xEF, 0xAC))

    # =========================================================================
    # SLIDE 12: Daily 75–90 Minute Active Training Circuit
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "Daily 75–90 Minute Active Training Circuit", "09 | DAILY ROUTINE")
    add_footer(s12, 12)
    
    c_h12 = Inches(1.82)
    add_card_content(s12, Inches(0.8), CONTENT_TOP, Inches(5.65), c_h12,
                     "Block 1: Warmup & Pattern Ignition (10 Min)",
                     [("Activity", "Solve 5-10 familiar speed tactical motifs in ChessBase or from Missed Tactics."),
                      ("Environment", "2D screen or ChessBase for rapid tactical priming."),
                      ("Purpose", "Awaken visual cortex; prime pattern recognition without calculation strain.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s12, Inches(0.8), CONTENT_TOP + c_h12 + Inches(0.16), Inches(5.65), c_h12,
                     "Block 2: Deep Effortful Calculation (45-50 Min)",
                     [("Activity", "Yusupov instructional lecture or 6-12 test problems under timed conditions."),
                      ("Environment", "Physical wooden board, notebook, timer. Strict hands-off discipline."),
                      ("Purpose", "Maximum effortful calculation. Build OTB stamina and candidate move filters.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s12, Inches(0.8), CONTENT_TOP + (c_h12 + Inches(0.16)) * 2, Inches(5.65), c_h12,
                     "Block 3: Practical Play & Human Post-Mortem (25-30 Min)",
                     [("Activity", "One 15+10 Rapid game (Opening Triad) + immediate engine-free post-mortem."),
                      ("Environment", "Lichess/Chess.com + ChessBase 'My_Games.cbh'."),
                      ("Purpose", "Convert study into tournament reflexes; extract all tactical blunders into CBH.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_fitted_diagram(s12, "diag_daily_session.png", Inches(6.75), CONTENT_TOP, Inches(5.78), CONTENT_HEIGHT,
                       "Timed Daily Study Circuit (80% Active Effort / 20% Post-Mortem Audit)")

    # =========================================================================
    # SLIDE 13: Time Management & Weekly Circuit for Working Adults
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    add_header(s13, "Weekly Study Circuit & Pacing for Busy Adults", "10 | TIME MANAGEMENT")
    add_footer(s13, 13)
    
    tbl_w = Inches(5.65)
    tbl_shape = s13.shapes.add_table(8, 3, Inches(0.8), CONTENT_TOP, tbl_w, CONTENT_HEIGHT)
    tbl13 = tbl_shape.table
    tbl13.columns[0].width = Inches(1.1)
    tbl13.columns[1].width = Inches(1.5)
    tbl13.columns[2].width = Inches(3.05)
    
    headers13 = ["Day", "Focus Area", "Core Activity & Methodology"]
    for i, title in enumerate(headers13):
        cell = tbl13.cell(0, i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_SLATE_DARK
        p = cell.text_frame.paragraphs[0]
        r = p.add_run()
        r.text = title
        r.font.name = FONT_FAMILY
        r.font.size = Pt(8.5)
        r.font.bold = True
        r.font.color.rgb = C_WHITE
        
    s13_data = [
        ("Monday", "Chapter Lecture", "30m board lecture setup + first 6 test problems written in notebook."),
        ("Tuesday", "Chapter Exam", "Complete remaining 6 test problems under 30m timer + strict grading."),
        ("Wednesday", "Play & Error Review", "1x 15+10 Rapid game (Opening Triad) + deep human post-mortem in CBH."),
        ("Thursday", "Retests & Tactics", "Quarantine retests from 'Yusupov_Retests.cbh' + 30m speed solving."),
        ("Friday", "Next Chapter Intro", "Next chapter lecture replay on wooden board + notebook notation."),
        ("Saturday", "Classical / Exam", "60-min complete 12-problem exam or 1 serious 30+20 classical match."),
        ("Sunday", "Active Rest", "0-30m Rest day. Culture, master broadcasts. Backup ChessBase DBs.")
    ]
    for row_idx, (day, focus, act) in enumerate(s13_data):
        bg = C_BG_LIGHT if row_idx % 2 == 1 else C_WHITE
        for col_idx, val in enumerate([day, focus, act]):
            cell = tbl13.cell(row_idx + 1, col_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            p = cell.text_frame.paragraphs[0]
            p.line_spacing = 1.15
            r = p.add_run()
            r.text = val
            r.font.name = FONT_FAMILY
            r.font.size = Pt(8.0)
            if col_idx == 0:
                r.font.bold = True
                r.font.color.rgb = C_SLATE_DARK
            else:
                r.font.color.rgb = C_BODY
    remove_shadow(tbl_shape)

    add_card_content(s13, Inches(6.75), CONTENT_TOP, Inches(5.78), Inches(2.78),
                     "Sustainable Pacing for Working Adults",
                     [("Consistency over Speed", "Do not rush. 1 chapter per 1.5 to 2 weeks is the gold standard for full retention."),
                      ("Total Study Hours", "Target 8 to 10 hours per week across 6 active days; 1 rest day is mandatory."),
                      ("Avoid Weekend Cramming", "60 minutes daily produces 5x more neural rewiring than a single 6-hour weekend binge."),
                      ("Long-Term Perspective", "Completing all 10 books in 24 months is a master-level achievement; protect the habit.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s13, Inches(6.75), CONTENT_TOP + Inches(2.96), Inches(5.78), Inches(2.84),
                     "The 30-Minute Maintenance Protocol (Busy Days)",
                     [("Never Break the Chain", "On intense workdays when 75-90m is impossible, execute this 30m routine:"),
                      ("10 Minutes", "Solve 5 speed tactical puzzles from 'My_Missed_Tactics.cbh' on screen."),
                      ("20 Minutes", "Solve exactly 2-3 Yusupov exam problems on the wooden board; write variations down."),
                      ("Psychological Value", "Keeps identity as a serious chess improver intact without breaking momentum.")],
                     title_color=C_AMBER, bg_color=C_BG_AMBER, border_color=RGBColor(0xFD, 0xBA, 0x74))

    # =========================================================================
    # SLIDE 14: Solo Adult Burnout Prevention & Fatal Traps
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    add_header(s14, "Solo Adult Burnout Prevention & Fatal Traps", "11 | BURNOUT PREVENTION")
    add_footer(s14, 14)
    
    col_w14 = Inches(5.65)
    card_h14 = Inches(5.80)
    
    add_card_content(s14, Inches(0.8), CONTENT_TOP, col_w14, card_h14,
                     "The Four Fatal Solo Traps",
                     [("Trap 1: The 'Orange Shock'", "Starting Yusupov Orange directly at 1350 Elo without a bridge. Results in 4/20 scores, ego collapse, and quitting within 3 weeks."),
                      ("Trap 2: The 'Rush Trap'", "Attempting to finish 1 book per month. 24 chapters x 12 problems = 288 master positions. Rushing destroys deep neural pattern retention."),
                      ("Trap 3: The 'Screen Trap'", "Reading Yusupov on tablet or Kindle without setting up the physical board. Produces zero visual stamina and promotes lazy skimming."),
                      ("Trap 4: The 'Engine Trap'", "Checking Stockfish immediately after playing or solving. Destroys independent analytical confidence and creates reliance on engine evaluations."),
                      ("Solo Improver Reality", "75% of solo adults quit Yusupov because they fall into these 4 traps. Recognizing them in advance makes you immune to burnout.")],
                     title_color=C_AMBER, bg_color=C_BG_AMBER, border_color=RGBColor(0xFD, 0xBA, 0x74), font_size=8.8, lead_size=9.2)

    add_card_content(s14, Inches(6.75), CONTENT_TOP, Inches(5.78), card_h14,
                     "The Antidotes & Solutions",
                     [("Antidote 1: The 4-Month Bridge Shield", "Giannatos + Chernev + Silman builds 1550+ tactical armor before opening Orange Book 1. Eliminates early test failure entirely."),
                      ("Antidote 2: Realistic Sustainable Pacing", "1 chapter every 1.5 to 2 weeks (8-10 hrs/week). Quality of calculation always trumps quantity of pages read."),
                      ("Antidote 3: Physical Board Only", "Staunton board and notebook on desk. If the wooden pieces are not set up, do not study. No casual couch reading."),
                      ("Antidote 4: Total Engine Ban", "Turn off engine during post-mortem review. Identify mistakes using your own brain first. Run engine only in the final 5 minutes to harvest blunders."),
                      ("Long-Term Triumph", "Following these antidotes guarantees 100% completion of all 10 volumes across 24 months, carrying you to 2100+ Elo.")],
                     title_color=C_GREEN, bg_color=C_BG_GREEN, border_color=RGBColor(0x86, 0xEF, 0xAC), font_size=8.8, lead_size=9.2)

    # =========================================================================
    # SLIDE 15: The Four Cardinal Rules of Yusupov Solo Mastery
    # =========================================================================
    s15 = prs.slides.add_slide(blank_layout)
    add_header(s15, "The Four Cardinal Rules of Yusupov Solo Mastery", "12 | CARDINAL RULES")
    add_footer(s15, 15)
    
    col_w15 = Inches(5.65)
    c_h15 = Inches(2.78)
    
    add_card_content(s15, Inches(0.8), CONTENT_TOP, col_w15, c_h15,
                     "Rule 1: Physical Board & Written Lines Only",
                     [("Hands-Off Discipline", "Never calculate from 2D screen or move physical pieces while calculating."),
                      ("Written Candidate Moves", "Candidate lines and opponent defensive replies must be recorded in ink before moving any piece."),
                      ("Eliminating Bluffing", "If it wasn't written on paper, you didn't see it. Zero self-delusion allowed.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s15, Inches(0.8), CONTENT_TOP + Inches(2.96), col_w15, Inches(2.84),
                     "Rule 2: Absolute 7-Day Quarantine Honesty",
                     [("Mandatory Lockout", "Scores below 10/20 must be logged into 'Yusupov_Retests.cbh' and locked for exactly 7 days."),
                      ("Zero Immediate Retests", "Never re-test on the same day; short-term visual memory creates fake comprehension."),
                      ("Clearance Standard", "Retesting quarantined chapters requires a higher standard: >= 16/20 points.")],
                     title_color=C_AMBER, bg_color=C_BG_AMBER, border_color=RGBColor(0xFD, 0xBA, 0x74))

    add_card_content(s15, Inches(6.75), CONTENT_TOP, Inches(5.78), c_h15,
                     "Rule 3: Enforce the 80/20 Active Training Split",
                     [("80% Effortful Solving & Play", "80% of weekly training time spent in active wooden board calculation and serious 15+10 tournament games."),
                      ("20% Post-Mortem Audit", "Exactly 20% allocated to engine-free review and logging blunders into 'My_Missed_Tactics.cbh'."),
                      ("No Passive Slop", "Zero hours wasted watching opening speedruns or clicking casual puzzle websites.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s15, Inches(6.75), CONTENT_TOP + Inches(2.96), Inches(5.78), Inches(2.84),
                     "Rule 4: Maintain the Opening Triad Freeze",
                     [("Frozen Skeletons", "Keep Queen's Gambit, Caro-Kann, and Slav trees locked at 6-8 moves in ChessBase."),
                      ("Zero Opening Exploration", "Do not deviate into novel sidelines, gambits, or YouTube opening traps."),
                      ("Positional Education", "Rely on pawn structure familiarity; channel 100% of study energy into Yusupov calculation.")],
                     title_color=C_GREEN, bg_color=C_BG_GREEN, border_color=RGBColor(0x86, 0xEF, 0xAC))

    # =========================================================================
    # SLIDE 16: Immediate 30-Day Launch Action Items
    # =========================================================================
    s16 = prs.slides.add_slide(blank_layout)
    bg16 = s16.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg16.fill.solid()
    bg16.fill.fore_color.rgb = C_SLATE_DARK
    bg16.line.fill.background()
    remove_shadow(bg16)
    
    tb16 = s16.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.733), Inches(0.8))
    tf16 = tb16.text_frame
    tf16.word_wrap = True
    p0 = tf16.paragraphs[0]
    r0 = p0.add_run()
    r0.text = "STRATEGIC EXECUTION BLUEPRINT"
    r0.font.name = FONT_FAMILY
    r0.font.size = Pt(9.5)
    r0.font.bold = True
    r0.font.color.rgb = RGBColor(0x38, 0xBD, 0xF8)
    
    p1 = tf16.add_paragraph()
    p1.space_before = Pt(2)
    r1 = p1.add_run()
    r1.text = "Immediate 30-Day Launch Action Items"
    r1.font.name = FONT_FAMILY
    r1.font.size = Pt(17.5)
    r1.font.bold = True
    r1.font.color.rgb = C_WHITE
    
    card_w16 = Inches(2.70)
    gap16 = Inches(0.28)
    card_h16 = Inches(5.20)
    top16 = Inches(1.50)
    
    navy_cards = [
        ("01 | HARDWARE & SOFTWARE",
         [("Physical Board", "Staunton #5/#6 wooden board on desk."),
          ("ChessBase", "Initialize 5-DB architecture suite."),
          ("Opening Trees", "Save 6-8 move MVTs for QG, Caro, Slav.")]),
        ("02 | TRACK COMMITMENT",
         [("Selected Track", "Full 10-Book Yusupov Marathon."),
          ("Launchpad", "Phase 1 Bridge (1350 -> 1550+)."),
          ("Weekly Target", "10.0 Hours / Week across 6 active days.")]),
        ("03 | FIRST 30-DAY MILESTONE",
         [("Tactics", "Giannatos Ch. 1-8 (core vocabulary)."),
          ("Game Flow", "Chernev Games 1-6 (Replay Training)."),
          ("Rapid Play", "15+10 games; engine-free post-mortem.")]),
        ("04 | CARDINAL TRAINING RULES",
         [("Strict No-Touch", "Never touch pieces until lines written."),
          ("Zero Engine", "No engine during game or first review."),
          ("Error Extraction", "Every tactical mistake logged in CBH.")])
    ]
    for i, (title, items) in enumerate(navy_cards):
        x = Inches(0.8) + i * (card_w16 + gap16)
        card = s16.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, top16, card_w16, card_h16)
        card.fill.solid()
        card.fill.fore_color.rgb = RGBColor(0x0F, 0x17, 0x2A)
        card.line.color.rgb = RGBColor(0x1E, 0x3A, 0x5F)
        card.line.width = Pt(1.0)
        remove_shadow(card)
        
        tb = s16.shapes.add_textbox(x + Inches(0.18), top16 + Inches(0.18), card_w16 - Inches(0.36), card_h16 - Inches(0.36))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p_t = tf.paragraphs[0]
        r_t = p_t.add_run()
        r_t.text = title
        r_t.font.name = FONT_FAMILY
        r_t.font.size = Pt(9.5)
        r_t.font.bold = True
        r_t.font.color.rgb = RGBColor(0x38, 0xBD, 0xF8)
        
        for item in items:
            p = tf.add_paragraph()
            p.space_before = Pt(8)
            p.space_after = Pt(2)
            p.line_spacing = 1.15
            lead, text = item
            
            r_l = p.add_run()
            r_l.text = lead + ": "
            r_l.font.name = FONT_FAMILY
            r_l.font.size = Pt(9.0)
            r_l.font.bold = True
            r_l.font.color.rgb = C_WHITE
            
            r_x = p.add_run()
            r_x.text = text
            r_x.font.name = FONT_FAMILY
            r_x.font.size = Pt(8.5)
            r_x.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)

    tb16_f = s16.shapes.add_textbox(Inches(0.8), Inches(7.08), Inches(11.733), Inches(0.28))
    tf16_f = tb16_f.text_frame
    p16_f = tf16_f.paragraphs[0]
    r16_f = p16_f.add_run()
    r16_f.text = "Chess Mastery Blueprint  |  16 of 16 Slides  |  Consolas Monospace Edition"
    r16_f.font.name = FONT_FAMILY
    r16_f.font.size = Pt(8.5)
    r16_f.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    prs.save(PPTX_OUT)
    print(f"Successfully generated solo adult Yusupov presentation at {PPTX_OUT}")

if __name__ == "__main__":
    build_presentation()
