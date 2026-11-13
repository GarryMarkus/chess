import os
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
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
    
    # Colors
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
    
    # -------------------------------------------------------------
    # Header & Footer
    # -------------------------------------------------------------
    def add_header(slide, title, category="STRATEGIC CHESS BLUEPRINT"):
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
        r1.text = "Chess Mastery Curriculum Comparison  |  1350 to 2100+ Elo  |  Consolas Monospace Edition"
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
            first_item = True
        else:
            first_item = False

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
    r0.text = "CHESS MASTERY CURRICULUM ARCHITECTURE"
    r0.font.name = FONT_FAMILY
    r0.font.size = Pt(13)
    r0.font.bold = True
    r0.font.color.rgb = RGBColor(0x38, 0xBD, 0xF8)
    
    p1 = tf1.add_paragraph()
    p1.space_before = Pt(8)
    r1 = p1.add_run()
    r1.text = "10-Book Yusupov Marathon vs. 6-Stage Modular Ladder"
    r1.font.name = FONT_FAMILY
    r1.font.size = Pt(26)
    r1.font.bold = True
    r1.font.color.rgb = C_WHITE
    
    p2 = tf1.add_paragraph()
    p2.space_before = Pt(6)
    r2 = p2.add_run()
    r2.text = "Complete Curriculum Architectures, In-Depth Evaluation & Execution Blueprint (1350 to 2100+ Elo)"
    r2.font.name = FONT_FAMILY
    r2.font.size = Pt(12)
    r2.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)
    
    cards_meta = [
        ("CORE INCLINATION", "Full 10-Book Yusupov Syllabus", "Complete Orange, Blue & Green series integrated."),
        ("BASELINE RATING", "1350 Current Elo Base", "Requires 4-month bridge before Yusupov Orange 1."),
        ("EVALUATION SCOPE", "Dual-Scenario Analysis", "Evaluated for Self-Study & Coach perspectives."),
        ("HORIZON & GOAL", "2100+ Master Elo", "18-24 months disciplined physical board study.")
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
    # SLIDE 3: Curriculum A Overview — What is the 10-Book Yusupov Marathon?
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Curriculum A: The Soviet 10-Book Examination Marathon", "PART 1: CURRICULUM A (YUSUPOV MARATHON)")
    add_footer(s3, 3)
    
    add_card_content(s3, Inches(0.8), CONTENT_TOP, Inches(5.65), Inches(2.78),
                     "The Mark Dvoretsky Coaching Lineage",
                     [("Soviet Tradition", "Distills elite Soviet training into a structured, linear diagnostic curriculum."),
                      ("Master Integrity", "Written exam gates eliminate amateur hand-waving ('I saw that idea')."),
                      ("Opponent Refutations", "Zero credit is awarded if opponent's best defense is missed."),
                      ("Holistic Integration", "Tactics, positional play, and endings intertwined across each book.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s3, Inches(0.8), CONTENT_TOP + Inches(2.96), Inches(5.65), Inches(2.84),
                     "10-Volume Total Curriculum Architecture",
                     [("10 Master Texts", "3 Orange (Fundamentals), 1 Revision & Exam, 3 Blue, 3 Green."),
                      ("Exercise Volume", "216 instructional chapters with 2,592 deeply annotated test positions."),
                      ("Pass/Fail Gates", "Each chapter ends with a 12-problem exam scored out of 20 points."),
                      ("Ultimate Destination", "Transforms club players into complete 2100-2200+ FIDE masters.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s3, Inches(6.75), CONTENT_TOP, Inches(5.78), Inches(2.78),
                     "Pedagogical Pillars of Soviet Mastery",
                     [("Candidate Variations", "Forces player to formulate multi-move written calculations."),
                      ("Zero Blind Spots", "No cherry-picking favorite topics; every deficiency is exposed."),
                      ("Patience & Stamina", "Builds psychological grit needed for grueling 4-hour OTB games."),
                      ("High Diagnostic Rigor", "Scores provide an unvarnished mirror of true playing strength.")],
                     title_color=C_AMBER, bg_color=C_BG_AMBER, border_color=RGBColor(0xFD, 0xBA, 0x74))

    add_card_content(s3, Inches(6.75), CONTENT_TOP + Inches(2.96), Inches(5.78), Inches(2.84),
                     "Why the 10-Book Syllabus is the Ultimate Benchmark",
                     [("Unified Voice", "One grandmaster syllabus from 1500 to 2200+ Elo; no conflicting methods."),
                      ("Proven History", "Used by grandmasters and elite academies worldwide for decades."),
                      ("Intellectual Armor", "Immunizes players against tactical blindness and premature moves."),
                      ("User's Primary Path", "The chosen master syllabus for deep, permanent chess competence.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_SKY, border_color=RGBColor(0xBA, 0xE6, 0xFD))

    # =========================================================================
    # SLIDE 4: Curriculum A — 4-Phase Linear Roadmap
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Curriculum A: 24-Month Linear Roadmap (Orange, Blue, Green)", "PART 1: CURRICULUM A (YUSUPOV MARATHON)")
    add_footer(s4, 4)
    
    card_h4 = Inches(1.82)
    add_card_content(s4, Inches(0.8), CONTENT_TOP, Inches(5.65), card_h4,
                     "Phase 1: Tactical Bridge (Months 1-4 | 1350 -> 1550+)",
                     [("Prerequisite Scope", "Giannatos Ch 1-23, Chernev Games 1-33, Silman Endgames Class E/D."),
                      ("Diagnostic Gate", "Score >= 10/20 on Build Up 1 Ch 1; Missed Tactics >= 90% accuracy."),
                      ("Core Purpose", "Protects a 1350 Elo learner from immediate demoralization.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s4, Inches(0.8), CONTENT_TOP + card_h4 + Inches(0.16), Inches(5.65), card_h4,
                     "Phase 2: Tier 1 Fundamentals / Orange (Months 5-12)",
                     [("Books 1-4", "Build Up 1, Boost 1, Evolution 1, Revision & Exam 1 (96 Ch, 1,152 pos)."),
                      ("Target Rating", "1650-1950 Online / 1600-1700 FIDE."),
                      ("Core Focus", "Eliminating 1-2 move tactical defects; basic pawn endgames.")],
                     title_color=C_AMBER, bg_color=C_BG_AMBER, border_color=RGBColor(0xFD, 0xBA, 0x74))

    add_card_content(s4, Inches(0.8), CONTENT_TOP + (card_h4 + Inches(0.16)) * 2, Inches(5.65), card_h4,
                     "Phases 3 & 4: Blue & Green Mastery (Months 13-24+)",
                     [("Tier 2 Blue (M13-18)", "Build Up 2, Boost 2, Evolution 2 (72 Ch, 864 pos) + Silman Reassess."),
                      ("Tier 3 Green (M19-24+)", "Build Up 3, Boost 3, Evolution 3 (72 Ch, 864 pos) -> 2100-2200+ FIDE."),
                      ("Outcome", "Master candidate move selection, Grandmaster prophylaxis, FIDE OTB.")],
                     title_color=C_GREEN, bg_color=C_BG_GREEN, border_color=RGBColor(0x86, 0xEF, 0xAC))

    add_fitted_diagram(s4, "diag_yusupov_phases.png", Inches(6.75), CONTENT_TOP, Inches(5.78), CONTENT_HEIGHT,
                       "Linear 2-Year Progression: Bridge -> Tier 1 -> Tier 2 -> Tier 3")

    # =========================================================================
    # SLIDE 5: Curriculum A — 4-Step Chapter Examination Protocol
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Curriculum A: The Soviet 4-Step Chapter Protocol", "PART 1: CURRICULUM A (YUSUPOV MARATHON)")
    add_footer(s5, 5)
    
    add_card_content(s5, Inches(0.8), CONTENT_TOP, Inches(5.65), CONTENT_HEIGHT,
                     "Standardized Chapter Execution Rules",
                     [("Step 1: 30-Minute Physical Lecture", "Set up every diagram position on Staunton board. Manually play out master games. Never scan casually from book."),
                      ("Step 2: 60-Minute 12-Problem Exam", "Set a 60-min timer. Hands off pieces! Write complete candidate variations, key moves, and opponent defensive replies down."),
                      ("Step 3: Strict Soviet Grading Matrix", "Score against Yusupov's point table. Award ZERO points if opponent's best defensive reply was missed. Total score out of 20 points."),
                      ("Step 4: The 7-Day Quarantine Retest", "Score >= 10/20: Chapter passed; advance to next. Score < 10/20: FAILED. Quarantined in 'Yusupov_Retests.cbh' for exactly 7 days. Retest requires >= 16/20 to clear."),
                      ("Zero-Compromise Standard", "Enforces absolute intellectual honesty. Prevents the common amateur trap of 'I saw that move' after looking at the answer.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT, font_size=9.0, lead_size=9.5)

    add_fitted_diagram(s5, "diag_chapter_protocol.png", Inches(6.75), CONTENT_TOP, Inches(5.78), CONTENT_HEIGHT,
                       "Exam Workflow: Lecture -> Test -> Score -> Gate / Quarantine")

    # =========================================================================
    # SLIDE 6: Curriculum A — Daily 75–90 Minute Training Session
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Curriculum A: Daily 75–90 Minute Active Training Circuit", "PART 1: CURRICULUM A (YUSUPOV MARATHON)")
    add_footer(s6, 6)
    
    c_h6 = Inches(1.82)
    add_card_content(s6, Inches(0.8), CONTENT_TOP, Inches(5.65), c_h6,
                     "Block 1: Warmup & Pattern Ignition (10 Min)",
                     [("Activity", "Solve 5-10 familiar speed tactical motifs from Woodpecker or Missed Tactics."),
                      ("Environment", "2D screen or ChessBase for rapid tactical priming."),
                      ("Purpose", "Awaken visual cortex; prime pattern recognition without calculation strain.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s6, Inches(0.8), CONTENT_TOP + c_h6 + Inches(0.16), Inches(5.65), c_h6,
                     "Block 2: Deep Effortful Calculation (45-50 Min)",
                     [("Activity", "Yusupov instructional lecture or 6-12 test problems under timed conditions."),
                      ("Environment", "Physical wooden board, notebook, timer. Strict hands-off discipline."),
                      ("Purpose", "Maximum effortful calculation. Build OTB stamina and candidate move filters.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s6, Inches(0.8), CONTENT_TOP + (c_h6 + Inches(0.16)) * 2, Inches(5.65), c_h6,
                     "Block 3: Practical Play & Human Audit (25-30 Min)",
                     [("Activity", "One 15+10 Rapid game (Opening Triad) + immediate engine-free post-mortem."),
                      ("Environment", "Lichess/Chess.com + ChessBase 'My_Games.cbh'."),
                      ("Purpose", "Convert study into tournament reflexes; extract all tactical blunders into CBH.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_fitted_diagram(s6, "diag_daily_session.png", Inches(6.75), CONTENT_TOP, Inches(5.78), CONTENT_HEIGHT,
                       "Timed Daily Study Circuit (80% Active Effort / 20% Post-Mortem Audit)")

    # =========================================================================
    # SLIDE 7: Curriculum B Overview — What is the 6-Stage Modular Ladder?
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Curriculum B: The Modern 6-Stage Modular Ladder", "PART 2: CURRICULUM B (MODULAR LADDER)")
    add_footer(s7, 7)
    
    add_card_content(s7, Inches(0.8), CONTENT_TOP, Inches(5.65), Inches(2.78),
                     "Cognitive Science & Decoupled Skill Mastery",
                     [("Skill Decoupling", "Separates tactical speed, strategic planning, and theoretical endgames."),
                      ("Spaced Repetition", "Woodpecker Method automates sub-5-second subconscious tactical alarms."),
                      ("Independent Pacing", "Allows rapid progress in endgames without waiting for tactical sets."),
                      ("Frequent Micro-Wins", "Bite-sized chapters maintain positive psychological momentum.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s7, Inches(0.8), CONTENT_TOP + Inches(2.96), Inches(5.65), Inches(2.84),
                     "Universal Continuum (0 to 2300+ Elo)",
                     [("Universal Continuum", "6 discrete stages accommodate any player from novice to master."),
                      ("Personal Entry Point", "Stage 3 (1200-1500 Elo) serves as the immediate launchpad at 1350."),
                      ("Low Burnout Friction", "Dropout risk is 15-25% compared to 70-80% for solo Yusupov raw."),
                      ("Curriculum Agility", "Books can be paused or accelerated based on tournament schedule.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_fitted_diagram(s7, "diag_modular_ladder.png", Inches(6.75), CONTENT_TOP, Inches(5.78), CONTENT_HEIGHT,
                       "The 6-Stage Modular Architecture (Tier I: 0-1500 | Tier II: 1500-2300+)")

    # =========================================================================
    # SLIDE 8: Curriculum B — Stages 1 to 3 (Novice to Club Launchpad)
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Curriculum B: Novice to Intermediate Club (Stages 1–3)", "PART 2: CURRICULUM B (MODULAR LADDER)")
    add_footer(s8, 8)
    
    add_card_content(s8, Inches(0.8), CONTENT_TOP, Inches(5.65), Inches(2.78),
                     "Stage 1: Absolute Beginner (0–800 Elo)",
                     [("Core Texts", "The Steps Method: Step 1 (Brunia & van Wijgerden) + Polgár 5334 (Mate-in-1)."),
                      ("Competencies", "Legal moves, board coordinates, algebraic notation, check vs checkmate."),
                      ("Mating Nets", "Ladder mate, King + Queen mate, King + Rook mate.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s8, Inches(0.8), CONTENT_TOP + Inches(2.96), Inches(5.65), Inches(2.84),
                     "Stage 2: Developing Player (800–1200 Elo)",
                     [("Core Texts", "Everyone's First Chess Workbook (Giannatos) + Winning Chess (Seirawan)."),
                      ("Competencies", "2-move tactical motifs (forks, pins, skewers, removing guards)."),
                      ("Principles", "Rapid central development, king safety, castling within first 8 moves.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s8, Inches(6.75), CONTENT_TOP, Inches(5.78), CONTENT_HEIGHT,
                     "Stage 3: Intermediate Club Player [1350 ENTRY POINT]",
                     [("Core Literature", "Chernev 'Logical Chess' (Replay Training) + Silman Endgames Parts 1-3 + Woodpecker Method (Easy 222 puzzles across 4-5 cycles)."),
                      ("Opening Triad", "Lock 6-8 move skeletons for Queen's Gambit, Caro-Kann, and Slav Defense."),
                      ("Tactical Reflexes", "Automate recognition of 2-3 move tactical combinations in under 5 seconds."),
                      ("Endgame Literacy", "Master King & Pawn opposition, Rule of the Square, triangulation, key squares."),
                      ("Middlegame Planning", "Formulate clear strategic plans based on pawn structure and open files."),
                      ("Graduation Gate", "Clear Woodpecker Easy Cycle 4 in < 120 mins with >= 95% accuracy; maintain stable 1500+ Rapid rating across 50 games.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_SKY, border_color=RGBColor(0xBA, 0xE6, 0xFD), font_size=9.0, lead_size=9.5)

    # =========================================================================
    # SLIDE 9: Curriculum B — Stages 4 to 6 (Advanced Strategy to Master)
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Curriculum B: Advanced Strategy to Master (Stages 4–6)", "PART 2: CURRICULUM B (MODULAR LADDER)")
    add_footer(s9, 9)
    
    card_w3 = Inches(3.72)
    gap3 = Inches(0.28)
    
    add_card_content(s9, Inches(0.8), CONTENT_TOP, card_w3, CONTENT_HEIGHT,
                     "Stage 4: Strong Club (1500–1800)",
                     [("Target Player", "Club competitors transitioning from tactical skirmishes to coherent strategy."),
                      ("Core Texts", "Michael Stean 'Simple Chess' (outposts, weak pawns, open files)."),
                      ("Imbalances", "Jeremy Silman 'How to Reassess Your Chess' (imbalance evaluation framework)."),
                      ("Endgame Core", "Jesús de la Villa '100 Endgames You Must Know' + Woodpecker Intermediate (760)."),
                      ("Graduation Gate", "Mastery of Lucena, Philidor, Vancura; >= 90% score on 100 Endgames tests.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT, font_size=8.8, lead_size=9.2)

    add_card_content(s9, Inches(0.8) + card_w3 + gap3, CONTENT_TOP, card_w3, CONTENT_HEIGHT,
                     "Stage 5: Tournament (1800–2100+)",
                     [("Target Player", "Advanced competitors pursuing expert strength and FIDE candidate master titles."),
                      ("Core Texts", "Johan Hellsten 'Mastering Chess Strategy' (the 400-page modern Soviet replacement)."),
                      ("Calculation Trees", "Axel Smith 'Pump Up Your Rating' (calculation trees & Woodpecker discipline)."),
                      ("Endgame Mastery", "De la Villa complex conversion drills against engine level 6."),
                      ("Graduation Gate", "Habitual prophylactic thinking ('what does my opponent want?'); FIDE Swiss performance >= 2000.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT, font_size=8.8, lead_size=9.2)

    add_card_content(s9, Inches(0.8) + (card_w3 + gap3) * 2, CONTENT_TOP, card_w3, CONTENT_HEIGHT,
                     "Stage 6: Master (2100–2300+)",
                     [("Target Player", "Master candidates, FIDE Masters, and elite tournament competitors."),
                      ("Core Texts", "Boris Gelfand 'Positional Decision Making' & 'Dynamic Decision Making'."),
                      ("Endgame Manual", "Mark Dvoretsky 'Dvoretsky's Endgame Manual' (the definitive encyclopedia)."),
                      ("Classical Games", "Zurich 1953 (Bronstein), My 60 Memorable Games (Fischer)."),
                      ("Graduation Gate", "Elite intuition in complex multi-piece endgames; official FIDE rating of 2200-2300+.")],
                     title_color=C_AMBER, bg_color=C_BG_AMBER, border_color=RGBColor(0xFD, 0xBA, 0x74), font_size=8.8, lead_size=9.2)

    # =========================================================================
    # SLIDE 10: Curriculum B — Weekly 6-Day Modular Schedule Circuit
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "Curriculum B: Weekly 6-Day Modular Schedule Circuit", "PART 2: CURRICULUM B (MODULAR LADDER)")
    add_footer(s10, 10)
    
    # Table on Left
    tbl_w = Inches(5.65)
    tbl_shape = s10.shapes.add_table(8, 3, Inches(0.8), CONTENT_TOP, tbl_w, CONTENT_HEIGHT)
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(1.1)
    tbl.columns[1].width = Inches(1.5)
    tbl.columns[2].width = Inches(3.05)
    
    headers10 = ["Day", "Focus Area", "Core Activity & Methodology"]
    for i, title in enumerate(headers10):
        cell = tbl.cell(0, i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_SLATE_DARK
        p = cell.text_frame.paragraphs[0]
        r = p.add_run()
        r.text = title
        r.font.name = FONT_FAMILY
        r.font.size = Pt(8.5)
        r.font.bold = True
        r.font.color.rgb = C_WHITE
        
    s10_data = [
        ("Monday", "Tactics Speed", "75m Woodpecker cycle (Easy 222 / Inter 760). Log missed shots in CBH."),
        ("Tuesday", "Strategy", "80m Simple Chess or Hellsten on physical board. Solve exercises."),
        ("Wednesday", "Endgames", "75m De la Villa 100 Endgames or Silman. Spar vs Stockfish level 6."),
        ("Thursday", "Game Flow", "80m Chernev or Zurich 1953 via ChessBase Replay Training (guess moves)."),
        ("Friday", "Tactics & Play", "85m Woodpecker speed solving + 1x 15+10 Rapid game (Opening Triad)."),
        ("Saturday", "Classical Match", "90-120m Long game (30+20 or 45+15). Deep engine-free post-mortem."),
        ("Sunday", "Active Rest", "0-30m Rest day. Culture, master broadcasts. Backup ChessBase DBs.")
    ]
    for row_idx, (day, focus, act) in enumerate(s10_data):
        bg = C_BG_LIGHT if row_idx % 2 == 1 else C_WHITE
        for col_idx, val in enumerate([day, focus, act]):
            cell = tbl.cell(row_idx + 1, col_idx)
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

    add_fitted_diagram(s10, "diag_weekly_schedule.png", Inches(6.75), CONTENT_TOP, Inches(5.78), CONTENT_HEIGHT,
                       "Modular 6-Day Weekly Training Loop")

    # =========================================================================
    # SLIDE 11: Side-by-Side Comparison Matrix
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Comprehensive Comparison Matrix: Curriculum A vs. B", "PART 3: IN-DEPTH COMPARISON & EVALUATION")
    add_footer(s11, 11)
    
    t_shape = s11.shapes.add_table(8, 3, Inches(0.8), CONTENT_TOP, Inches(11.733), CONTENT_HEIGHT)
    tbl11 = t_shape.table
    tbl11.columns[0].width = Inches(2.3)
    tbl11.columns[1].width = Inches(4.7)
    tbl11.columns[2].width = Inches(4.733)
    
    headers11 = ["Evaluation Dimension", "Curriculum A: 10-Book Yusupov Marathon", "Curriculum B: Modern 6-Stage Modular Ladder"]
    for i, title in enumerate(headers11):
        cell = tbl11.cell(0, i)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_SLATE_DARK
        p = cell.text_frame.paragraphs[0]
        r = p.add_run()
        r.text = title
        r.font.name = FONT_FAMILY
        r.font.size = Pt(8.5)
        r.font.bold = True
        r.font.color.rgb = C_WHITE
        
    matrix_rows = [
        ("Target Rating & Entry Point", "1500-2200+ FIDE. Effective entry ~1500+; requires 4-month bridge at 1350.", "0-2300+ FIDE. Universal continuum; Personal Entry: Stage 3 (1200-1500)."),
        ("Book Count & Problem Volume", "10 Volumes: 216 instructional chapters, 2,592 deeply annotated test problems.", "8 Curated Texts: ~1,500 targeted puzzles + 100 essential endgames + 150 master games."),
        ("Timeline to 2000+ Elo", "24-36 Months of unyielding linear progression (10-14 hrs/week).", "18-24 Months with agile stage-gating (8-10 hrs/week, high adaptability)."),
        ("Pedagogical Methodology", "Soviet Exam Model: 30m lecture -> 12 written exam problems with 10/20 gate.", "Modular Spaced-Repetition: Woodpecker reflex automation + De la Villa endgames."),
        ("Calculation & Prophylaxis", "Unmatched, punishing depth down to move 4-6; penalizes missing defenses.", "Layered progression: pattern recognition -> candidate move filters -> Hellsten."),
        ("Endgame Training Model", "Integrated piecemeal: every 4th chapter across 10 books; fragmented.", "Systematic progression: Silman's rating hurdles -> De la Villa 100 Endgames."),
        ("Burnout / Dropout Risk", "Extremely High (70-80% dropout for solo learners without a coach & bridge).", "Low to Moderate (15-25% dropout); frequent micro-wins and varied study.")
    ]
    for row_idx, (dim, col_a, col_b) in enumerate(matrix_rows):
        bg = C_BG_LIGHT if row_idx % 2 == 1 else C_WHITE
        for col_idx, val in enumerate([dim, col_a, col_b]):
            cell = tbl11.cell(row_idx + 1, col_idx)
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
    remove_shadow(t_shape)

    # =========================================================================
    # SLIDE 12: Scenario 1 Evaluation — The Self-Study Perspective
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "Scenario 1: Self-Study Perspective (Solo Adult Improver)", "PART 3: IN-DEPTH COMPARISON & EVALUATION")
    add_footer(s12, 12)
    
    col_w12 = Inches(5.65)
    card_h12 = Inches(5.80)
    
    add_card_content(s12, Inches(0.8), CONTENT_TOP, col_w12, card_h12,
                     "The 10-Book Yusupov Path (User's Favored Track)",
                     [("Why It Builds Master Calculation", "Forces exhaustive candidate move trees and opponent defenses in writing. Completely eliminates shallow puzzle clicking."),
                      ("Zero Blind Spots", "One unified curriculum across tactics, strategy, positional play, and endings. No wondering what book to read next."),
                      ("The 1350 Elo Hazard", "Yusupov Orange assumes 1500+ calculation habits. Raw entry triggers 4/20 scores and demoralization (75% solo dropout rate)."),
                      ("The Solo Survival Formula", "1. Complete Phase 1 Bridge (Giannatos + Chernev + Silman).\n2. Enforce 80/20 physical board calculation rule.\n3. Honor 7-day quarantine in 'Retests.cbh' without cheating.\n4. Accept 1-2 weeks per chapter pace."),
                      ("Self-Study Verdict", "Fully validated and endorsed as the ultimate master foundation, provided the 4-Month Bridge is completed first.")],
                     title_color=C_GREEN, bg_color=C_BG_GREEN, border_color=RGBColor(0x86, 0xEF, 0xAC), font_size=8.8, lead_size=9.2)

    add_card_content(s12, Inches(6.75), CONTENT_TOP, Inches(5.78), card_h12,
                     "The Modular Ladder Alternative for Solo Study",
                     [("Cognitive Ease", "Decoupled skill tracks allow quick wins. If stuck in endgames, player can still advance tactical speed via Woodpecker."),
                      ("Spaced-Repetition Feedback", "Woodpecker cycle times provide immediate objective proof of improving reflex speed (sub-5s alarms)."),
                      ("Low Psychological Friction", "Dropout rate stays under 20% due to frequent micro-victories and diverse daily formats."),
                      ("Self-Study Tradeoff", "Requires strong self-discipline to maintain balance across multiple separate books without skipping difficult strategic texts."),
                      ("Analytical Comparison", "Modular Ladder is faster and easier for casual self-study, but Yusupov's linear written rigor builds deeper classical tournament toughness.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_SKY, border_color=RGBColor(0xBA, 0xE6, 0xFD), font_size=8.8, lead_size=9.2)

    # =========================================================================
    # SLIDE 13: Scenario 2 Evaluation — The Coach Perspective
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    add_header(s13, "Scenario 2: Real-World Coach Perspectives (Soviet vs. Academy)", "PART 3: IN-DEPTH COMPARISON & EVALUATION")
    add_footer(s13, 13)
    
    add_card_content(s13, Inches(0.8), CONTENT_TOP, Inches(5.65), CONTENT_HEIGHT,
                     "The Traditional Soviet / Performance Coach",
                     [("Coach Profile", "Grandmaster or International Master working 1-on-1 with an ambitious student aiming for 2000-2200+ FIDE."),
                      ("Vehement Champion of", "Curriculum A (The 10-Book Yusupov Marathon)."),
                      ("Diagnostic Ruthlessness", "Ruthlessly exposes every tactical defect, calculation laziness, and visualization blind spot."),
                      ("Enforced Written Variations", "The student must write down candidate lines and opponent refutations on paper. Eliminates sloppy hand-waving."),
                      ("Targeted Remediation", "The coach does not need to invent diagnostic tests; Yusupov's point matrix provides ready-made diagnostic data for weekly lessons."),
                      ("Key Prerequisite", "Requires a highly disciplined, psychologically resilient student with 10-14+ hours weekly capacity.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT, font_size=8.8, lead_size=9.2)

    add_card_content(s13, Inches(6.75), CONTENT_TOP, Inches(5.78), CONTENT_HEIGHT,
                     "The Modern Academy / Group Director",
                     [("Coach Profile", "Director of a modern chess academy or group coaching program training diverse cohorts (600 to 2200+ Elo)."),
                      ("Resounding Champion of", "Curriculum B (The 6-Stage Modular Ladder)."),
                      ("Universal Scalability", "Yusupov is unusable for club players under 1500 Elo. The Modular Ladder provides seamless entry at any rating band (Stage 1 to 6)."),
                      ("Zero-Dropout Retention", "Frequent micro-victories, bite-sized chapters, and positive reinforcement keep student attrition under 20%."),
                      ("Objective Measurable Progress", "Woodpecker cycle times track speed; 100 Endgames drills verify technical competence; Hellsten develops strategic planning."),
                      ("Portability", "Can be recommended to any student, parent, or adult improver immediately without custom diagnostic triage.")],
                     title_color=C_AMBER, bg_color=C_BG_AMBER, border_color=RGBColor(0xFD, 0xBA, 0x74), font_size=8.8, lead_size=9.2)

    # =========================================================================
    # SLIDE 14: Execution Blueprint — Conquering the 10-Book Yusupov Marathon
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    add_header(s14, "Mastery Execution: Conquering the 10-Book Yusupov Syllabus", "PART 4: EXECUTION BLUEPRINT (10-BOOK YUSUPOV)")
    add_footer(s14, 14)
    
    add_card_content(s14, Inches(0.8), CONTENT_TOP, Inches(5.65), Inches(2.78),
                     "Affirming the 10-Book Commitment",
                     [("Definitive Syllabus", "Taking all 10 volumes into the syllabus gives a complete, master-level education from 1500 to 2200+ FIDE."),
                      ("Zero Compromises", "No shortcuts or superficial puzzle solving. Every theme is calculated to depth with written candidate moves."),
                      ("Total Structure", "Orange (Fundamentals) -> Blue (Beyond Basics) -> Green (Mastery). Total: 216 chapters, 2,592 test positions.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s14, Inches(0.8), CONTENT_TOP + Inches(2.96), Inches(5.65), Inches(2.84),
                     "The 4-Phase 24-Month Roadmap",
                     [("M1-4 (Bridge)", "Giannatos Ch 1-23 + Chernev (Games 1-33) + Silman Endgames Class E/D."),
                      ("M5-12 (Orange)", "Build Up 1, Boost 1, Evolution 1, Revision & Exam 1 (96 chapters, 1,152 pos)."),
                      ("M13-18 (Blue)", "Build Up 2, Boost 2, Evolution 2 (72 chapters, 864 pos) + Silman Reassess."),
                      ("M19-24+ (Green)", "Build Up 3, Boost 3, Evolution 3 (72 chapters, 864 pos) -> Classical FIDE OTB.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_card_content(s14, Inches(6.75), CONTENT_TOP, Inches(5.78), CONTENT_HEIGHT,
                     "The Four Cardinal Rules of Yusupov Solo Mastery",
                     [("Rule 1: Physical Board & Written Lines Only", "Never calculate from 2D screen. Candidate variations and opponent defensive refutations must be recorded in ink before moving pieces."),
                      ("Rule 2: Absolute Quarantine Honesty", "Scores < 10/20 must be logged into 'Yusupov_Retests.cbh' and locked for exactly 7 days. Retest requires >= 16/20 to clear."),
                      ("Rule 3: Enforce the 80/20 Training Split", "80% of weekly training time spent in active physical board calculation & Rapid play; exactly 20% in post-mortem review and blunder logging."),
                      ("Rule 4: Maintain the Opening Triad Freeze", "Do not deviate into novel opening sidelines. Keep Queen's Gambit, Caro-Kann, and Slav trees locked at 6-8 moves until Tier 2 is cleared.")],
                     title_color=C_AMBER, bg_color=C_BG_AMBER, border_color=RGBColor(0xFD, 0xBA, 0x74), font_size=9.0, lead_size=9.5)

    # =========================================================================
    # SLIDE 15: Decision Logic & Pathway Validation
    # =========================================================================
    s15 = prs.slides.add_slide(blank_layout)
    add_header(s15, "Curriculum Decision Logic & Pathway Validation", "PART 4: EXECUTION BLUEPRINT (10-BOOK YUSUPOV)")
    add_footer(s15, 15)
    
    add_card_content(s15, Inches(0.8), CONTENT_TOP, Inches(5.65), Inches(2.78),
                     "Why the 10-Book Yusupov Choice is Validated",
                     [("High Ambition", "Matches a player committed to reaching 2000-2100+ Elo with zero gaps."),
                      ("Discipline over Speed", "Prioritizes deep calculation habits over superficial rating dopamine."),
                      ("Written Accountability", "Eliminates self-delusion; ensures true comprehension of master chess.")],
                     title_color=C_GREEN, bg_color=C_BG_GREEN, border_color=RGBColor(0x86, 0xEF, 0xAC))

    add_card_content(s15, Inches(0.8), CONTENT_TOP + Inches(2.96), Inches(5.65), Inches(2.84),
                     "Strategic De-Risking via the 4-Month Bridge",
                     [("Eliminating Early Shock", "Bridge builds tactical vocabulary to 1550 Elo before starting Orange 1."),
                      ("Active Board Routine", "Establishes daily 75-90m study habit before facing hard 12-problem exams."),
                      ("Confidence Armor", "Clearing Giannatos & Chernev creates psychological momentum to conquer all 10 books.")],
                     title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT)

    add_fitted_diagram(s15, "diag_decision_tree.png", Inches(6.75), CONTENT_TOP, Inches(5.78), CONTENT_HEIGHT,
                       "Curriculum Selection Decision Logic")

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

    # Footer for slide 16
    tb16_f = s16.shapes.add_textbox(Inches(0.8), Inches(7.08), Inches(11.733), Inches(0.28))
    tf16_f = tb16_f.text_frame
    p16_f = tf16_f.paragraphs[0]
    r16_f = p16_f.add_run()
    r16_f.text = "Chess Mastery Blueprint  |  16 of 16 Slides  |  Consolas Monospace Edition"
    r16_f.font.name = FONT_FAMILY
    r16_f.font.size = Pt(8.5)
    r16_f.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    # Save
    prs.save(PPTX_OUT)
    print(f"Successfully generated 16-slide presentation at {PPTX_OUT}")

if __name__ == "__main__":
    build_presentation()
