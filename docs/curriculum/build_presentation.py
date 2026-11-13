import os
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls

def remove_shadow(shape):
    spPr = shape._element.spPr
    # Remove existing effectLst if any
    for child in list(spPr):
        if child.tag.endswith('effectLst'):
            spPr.remove(child)
    # Add empty effectLst to disable shadow
    spPr.append(parse_xml(f'<a:effectLst {nsdecls("a")}/>'))

def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # -------------------------------------------------------------
    # Palette
    # -------------------------------------------------------------
    C_SLATE_DARK  = RGBColor(0x1E, 0x29, 0x3B)  # #1E293B
    C_NAVY_TEAL   = RGBColor(0x0F, 0x4C, 0x81)  # #0F4C81
    C_SKY_BLUE    = RGBColor(0x02, 0x84, 0xC7)  # #0284C7
    C_AMBER       = RGBColor(0xD9, 0x77, 0x06)  # #D97706
    C_BODY        = RGBColor(0x1F, 0x29, 0x37)  # #1F2937
    C_MUTED       = RGBColor(0x47, 0x55, 0x69)  # #475569
    C_BORDER      = RGBColor(0xCB, 0xD5, 0xE1)  # #CBD5E1 (Clean uniform border)
    C_BG_LIGHT    = RGBColor(0xF8, 0xFA, 0xFC)  # #F8FAFC
    C_BG_SKY      = RGBColor(0xF0, 0xF9, 0xFF)  # #F0F9FF
    C_BG_AMBER    = RGBColor(0xFF, 0xFB, 0xEB)  # #FFFBEB
    C_WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
    
    FONT_FAMILY = "Consolas"
    diagrams_dir = os.path.join("docs", "curriculum", "diagrams")
    blank_layout = prs.slide_layouts[6]
    
    # -------------------------------------------------------------
    # Header & Footer System
    # -------------------------------------------------------------
    def add_header(slide, title, category="STRATEGIC CHESS BLUEPRINT"):
        # Header text box
        tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.32), Inches(11.733), Inches(0.55))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        
        # Category Tracker
        p0 = tf.paragraphs[0]
        p0.space_after = Pt(1)
        r0 = p0.add_run()
        r0.text = category.upper()
        r0.font.name = FONT_FAMILY
        r0.font.size = Pt(9.5)
        r0.font.bold = True
        r0.font.color.rgb = C_NAVY_TEAL
        
        # Main Title
        p1 = tf.add_paragraph()
        p1.space_before = Pt(0)
        p1.space_after = Pt(0)
        r1 = p1.add_run()
        r1.text = title
        r1.font.name = FONT_FAMILY
        r1.font.size = Pt(17.5)
        r1.font.bold = True
        r1.font.color.rgb = C_SLATE_DARK
        
        # Crisp separator line placed closely under heading text at y = 0.92 in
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
        # Card background rectangle with uniform border and NO shadow
        card = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1.0)
        remove_shadow(card)
        
        # Text box inside card with controlled inner margins
        inner_pad_x = Inches(0.22)
        inner_pad_y = Inches(0.14)
        tb = slide.shapes.add_textbox(left + inner_pad_x, top + inner_pad_y, width - 2 * inner_pad_x, height - 2 * inner_pad_y)
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        
        # Card title
        p0 = tf.paragraphs[0]
        p0.space_after = Pt(4)
        r0 = p0.add_run()
        r0.text = title
        r0.font.name = FONT_FAMILY
        r0.font.size = Pt(11.5)
        r0.font.bold = True
        r0.font.color.rgb = title_color
        
        # Card items
        for item in items:
            p = tf.add_paragraph()
            p.space_after = Pt(2.5)
            p.line_spacing = 1.12
            if isinstance(item, tuple):
                lead, body = item
                r_lead = p.add_run()
                r_lead.text = lead + " "
                r_lead.font.name = FONT_FAMILY
                r_lead.font.size = Pt(lead_size)
                r_lead.font.bold = True
                r_lead.font.color.rgb = C_SLATE_DARK
                
                r_body = p.add_run()
                r_body.text = body
                r_body.font.name = FONT_FAMILY
                r_body.font.size = Pt(font_size)
                r_body.font.color.rgb = C_BODY
            else:
                r = p.add_run()
                r.text = item
                r.font.name = FONT_FAMILY
                r.font.size = Pt(font_size)
                r.font.color.rgb = C_BODY

    def add_fitted_diagram(slide, img_filename, left, top, max_w, max_h, bg_card=True, card_title=None):
        img_path = os.path.join(diagrams_dir, img_filename)
        if not os.path.exists(img_path):
            return
            
        if bg_card:
            card = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, max_w, max_h)
            card.fill.solid()
            card.fill.fore_color.rgb = C_WHITE
            card.line.color.rgb = C_BORDER
            card.line.width = Pt(1.0)
            remove_shadow(card)
            
        header_offset = Inches(0.0)
        if card_title:
            tb = slide.shapes.add_textbox(left + Inches(0.20), top + Inches(0.12), max_w - Inches(0.40), Inches(0.30))
            tf = tb.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            r = p.add_run()
            r.text = card_title
            r.font.name = FONT_FAMILY
            r.font.size = Pt(10.0)
            r.font.bold = True
            r.font.color.rgb = C_NAVY_TEAL
            header_offset = Inches(0.30)

        im = Image.open(img_path)
        iw, ih = im.size
        
        pad_x = Inches(0.20)
        pad_y = Inches(0.15)
        avail_w = max_w - 2 * pad_x
        avail_h = max_h - 2 * pad_y - header_offset
        
        scale = min(avail_w / iw, avail_h / ih)
        w = iw * scale
        h = ih * scale
        
        img_left = left + (max_w - w) / 2
        img_top = top + header_offset + (avail_h + pad_y - h) / 2
        
        slide.shapes.add_picture(img_path, img_left, img_top, width=w, height=h)

    # Grid Constants with compact header spacing
    CONTENT_TOP = Inches(1.08)
    CONTENT_HEIGHT = Inches(5.80)  # From 1.08 to 6.88, leaves 0.20 in clear space above footer
    COL_LEFT_W = Inches(5.7)
    COL_RIGHT_W = Inches(5.733)
    COL_RIGHT_X = Inches(6.8)

    # =============================================================
    # SLIDE 1: Title Slide (Dark Theme)
    # =============================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = C_SLATE_DARK
    bg1.line.fill.background()
    remove_shadow(bg1)
    
    tb1 = s1.shapes.add_textbox(Inches(1.0), Inches(1.3), Inches(11.333), Inches(4.5))
    tf1 = tb1.text_frame
    tf1.word_wrap = True
    
    p = tf1.paragraphs[0]
    p.space_after = Pt(6)
    r = p.add_run()
    r.text = "STRATEGIC CURRICULUM BLUEPRINT"
    r.font.name = FONT_FAMILY
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x38, 0xBD, 0xF8)
    
    p = tf1.add_paragraph()
    p.space_after = Pt(10)
    r = p.add_run()
    r.text = "CHESS MASTERY CURRICULUM COMPARISON"
    r.font.name = FONT_FAMILY
    r.font.size = Pt(28)
    r.font.bold = True
    r.font.color.rgb = C_WHITE
    
    p = tf1.add_paragraph()
    p.space_after = Pt(12)
    r = p.add_run()
    r.text = "10-Book Yusupov Marathon vs. 6-Stage Modular Ladder"
    r.font.name = FONT_FAMILY
    r.font.size = Pt(19)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)
    
    p = tf1.add_paragraph()
    p.space_after = Pt(24)
    r = p.add_run()
    r.text = "Pedagogical Architecture, Calculation Hygiene & Rating ROI (1350 Elo to 2100+ Elo)"
    r.font.name = FONT_FAMILY
    r.font.size = Pt(13)
    r.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)
    
    badges = [
        ("BASELINE", "1350 Elo Improver"),
        ("TARGET", "2000–2100+ FIDE"),
        ("CALCULATION", "Strict No-Touch Board"),
        ("SOFTWARE", "5-Database ChessBase")
    ]
    b_w = Inches(2.6)
    b_gap = Inches(0.3)
    start_x = Inches(1.0)
    for i, (k, v) in enumerate(badges):
        x = start_x + i * (b_w + b_gap)
        card = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, Inches(5.35), b_w, Inches(1.1))
        card.fill.solid()
        card.fill.fore_color.rgb = RGBColor(0x0F, 0x17, 0x2A)
        card.line.color.rgb = RGBColor(0x33, 0x41, 0x55)
        card.line.width = Pt(1.0)
        remove_shadow(card)
        
        tb = s1.shapes.add_textbox(x + Inches(0.15), Inches(5.42), b_w - Inches(0.3), Inches(0.95))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.space_after = Pt(3)
        r = p.add_run()
        r.text = k
        r.font.name = FONT_FAMILY
        r.font.size = Pt(9.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x38, 0xBD, 0xF8)
        
        p2 = tf.add_paragraph()
        r2 = p2.add_run()
        r2.text = v
        r2.font.name = FONT_FAMILY
        r2.font.size = Pt(10.5)
        r2.font.bold = True
        r2.font.color.rgb = C_WHITE

    # =============================================================
    # SLIDE 2: Baseline Setup & Technical Infrastructure (FIXED OVERFLOW)
    # =============================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Active-Learning Workflow & Technical Infrastructure", "01 | TECHNICAL FOUNDATION")
    add_footer(s2, 2)
    
    # 3 cards with generous height (1.82 in each, 0.16 in gap -> 5.78 in total)
    c_h = Inches(1.82)
    gap = Inches(0.16)
    
    add_card_content(s2, Inches(0.8), CONTENT_TOP, COL_LEFT_W, c_h,
                     "Strict Physical Board Discipline", [
                         ("Staunton Board:", "Full-sized wooden board (#5/#6) for all primary solving."),
                         ("No-Touch Rule:", "Calculate lines to completion; write moves before touching."),
                         ("Visualization:", "Builds classical OTB stamina; stops 2D screen clicking habits.")
                     ], title_color=C_NAVY_TEAL, font_size=9.0, lead_size=9.5)
                     
    add_card_content(s2, Inches(0.8), CONTENT_TOP + c_h + gap, COL_LEFT_W, c_h,
                     "ChessBase 5-Database Architecture", [
                         ("My_Games.cbh:", "Personal Rapid & classical games with human post-mortems."),
                         ("Repertoire.cbh:", "Frozen opening trees for Queen's Gambit, Caro-Kann, Slav."),
                         ("Missed_Tactics.cbh:", "Blunders harvested for automated spaced-repetition loops."),
                         ("Retests.cbh:", "Quarantined failed exam chapters (mandatory 7-day lockout).")
                     ], title_color=C_NAVY_TEAL, font_size=9.0, lead_size=9.5)
                     
    add_card_content(s2, Inches(0.8), CONTENT_TOP + 2 * (c_h + gap), COL_LEFT_W, c_h,
                     "Classical Opening Triad (6–8 Move MVTs)", [
                         ("White (QG 1.d4 d5 2.c4):", "Central space control & deep positional education."),
                         ("Black (Caro 1.e4 c6):", "Solid pawn structure, predictable pawn breaks (...c5)."),
                         ("Black (Slav 1.d4 d5):", "Harmonizes with Caro-Kann spine; active piece play.")
                     ], title_color=C_NAVY_TEAL, font_size=9.0, lead_size=9.5)
                     
    add_fitted_diagram(s2, "diag_baseline.png", COL_RIGHT_X, CONTENT_TOP, COL_RIGHT_W, CONTENT_HEIGHT,
                       card_title="System Workflow: Board <-> ChessBase <-> Opening Triad")

    # =============================================================
    # SLIDE 3: Part 1 — Executive Paradigm Comparison
    # =============================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Pedagogical Philosophy: Soviet Exam vs. Modular Spaced-Repetition", "PART 1: SIDE-BY-SIDE EVALUATION")
    add_footer(s3, 3)
    
    c_h = Inches(2.80)
    gap = Inches(0.18)
    
    add_card_content(s3, Inches(0.8), CONTENT_TOP, COL_LEFT_W, c_h,
                     "Curriculum A: The Soviet Examination Paradigm", [
                         ("Mark Dvoretsky Tradition:", "Exhaustive, linear track treating chess as an exact diagnostic science."),
                         ("Written Exam Gates:", "Every chapter tests 12 positions with written lines. Fail <10/20 requires 7-day quarantine."),
                         ("Exhausting Depth:", "Uncompromising calculation depth; penalizes superficial checks down to move 4–6."),
                         ("Demoralization Risk:", "70–80% dropout rate for solo adult improvers due to repeated failed tests.")
                     ], title_color=C_SLATE_DARK, bg_color=C_BG_LIGHT, font_size=9.0, lead_size=9.5)
                     
    add_card_content(s3, Inches(0.8), CONTENT_TOP + c_h + gap, COL_LEFT_W, c_h,
                     "Curriculum B: The Modular Spaced-Repetition Paradigm", [
                         ("Cognitive Science Driven:", "Decouples tactical pattern recognition, endgame templates, and strategy."),
                         ("High-Frequency Wins:", "Spaced repetition (Woodpecker Method) automates subconscious sub-5-second reflexes."),
                         ("Rating-Gated Modules:", "Clear entry points (Stage 1 to 6) allowing any player to plug in without gaps."),
                         ("Sustainability:", "Low burnout risk (15–25%); variety across books maintains high motivation.")
                     ], title_color=C_NAVY_TEAL, bg_color=C_BG_SKY, font_size=9.0, lead_size=9.5)
                     
    add_fitted_diagram(s3, "diag_comparison_flow.png", COL_RIGHT_X, CONTENT_TOP, COL_RIGHT_W, CONTENT_HEIGHT,
                       card_title="Architectural Comparison: Linear Exam vs Modular Loop")

    # =============================================================
    # SLIDE 4: Part 1 — Comprehensive Comparison Matrix
    # =============================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Comprehensive Comparison Matrix: Curriculum A vs. Curriculum B", "PART 1: COMPARATIVE ANALYSIS")
    add_footer(s4, 4)
    
    tbl_shape = s4.shapes.add_table(9, 3, Inches(0.8), CONTENT_TOP, Inches(11.733), CONTENT_HEIGHT)
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(2.4)
    tbl.columns[1].width = Inches(4.65)
    tbl.columns[2].width = Inches(4.683)
    
    headers = ["Evaluation Dimension", "Curriculum A: 10-Book Yusupov Marathon", "Curriculum B: Modern 6-Stage Modular Ladder"]
    matrix_rows = [
        ("Target Rating & Entry Point", "1500–2200+ FIDE. Effective entry ~1500+; requires 4-month bridge at 1350.", "0–2300+ FIDE. Universal continuum; Personal Entry: Stage 3 (1200–1500)."),
        ("Book Count & Problem Volume", "10 Volumes: 216 instructional chapters, 2,592 deeply annotated test problems.", "8 Curated Texts: ~1,500 targeted puzzles + 100 essential endgames + 150 master games."),
        ("Timeline to 2000+ Elo", "24–36 Months of unyielding linear progression (10–14 hrs/week).", "18–24 Months with agile stage-gating (8–10 hrs/week, high adaptability)."),
        ("Pedagogical Methodology", "Soviet Exam Model: 30m lecture -> 12 written exam problems with 10/20 gate.", "Modular Spaced-Repetition: Woodpecker reflex automation + De la Villa endgames."),
        ("Calculation & Prophylaxis", "Unmatched, punishing depth down to move 4–6; penalizes missing defenses.", "Layered progression: pattern recognition -> candidate move filters -> Hellsten."),
        ("Endgame Training Model", "Integrated piecemeal: every 4th chapter across 10 books; fragmented.", "Systematic progression: Silman's rating hurdles -> De la Villa 100 Endgames."),
        ("Burnout / Dropout Risk", "Extremely High (70–80% dropout for solo learners without a coach).", "Low to Moderate (15–25% dropout); frequent micro-wins and varied study."),
        ("Coaching & Scalability", "Poor for <1500 Elo. Ideal only for dedicated individual 1-on-1 coaching.", "Exceptional universality. Can be deployed for any student from 0 to 2300+ Elo.")
    ]
    
    for c_idx, h_text in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_SLATE_DARK
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT
        r = p.add_run()
        r.text = h_text
        r.font.name = FONT_FAMILY
        r.font.size = Pt(9.5)
        r.font.bold = True
        r.font.color.rgb = C_WHITE
        
    for r_idx, (d, ya, yb) in enumerate(matrix_rows):
        row_idx = r_idx + 1
        bg = C_BG_LIGHT if r_idx % 2 == 1 else C_WHITE
        for c_idx, val in enumerate([d, ya, yb]):
            cell = tbl.cell(row_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            r = p.add_run()
            r.text = val
            r.font.name = FONT_FAMILY
            r.font.size = Pt(8.5)
            r.font.bold = (c_idx == 0)
            r.font.color.rgb = C_SLATE_DARK if c_idx == 0 else C_BODY

    # =============================================================
    # SLIDE 5: Part 1 — Gemini's Analytical Recommendation
    # =============================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Gemini's Analytical Verdict: Rating ROI & The Hybrid Path", "PART 1: EXPERT VERDICT")
    add_footer(s5, 5)
    
    c_h = Inches(2.80)
    gap = Inches(0.18)
    
    add_card_content(s5, Inches(0.8), CONTENT_TOP, COL_LEFT_W, c_h,
                     "Why Curriculum B Wins for Self-Study (at 1350 Elo)", [
                         ("Overcoming Cognitive Friction:", "Yusupov Orange assumes mature candidate hygiene. At 1350 Elo, early diagnostic failures (4/20 or 6/20) cause demoralization."),
                         ("The Modular Flywheel:", "Separating game narrative (Chernev), practical endings (Silman/De la Villa), tactical reflex (Woodpecker), and strategy prevents bottlenecks."),
                         ("Sustainable Motor Memory:", "Accelerating Woodpecker spaced repetition ingrains subconscious tactical alarms in under 5 seconds, transforming rapid performance.")
                     ], title_color=C_SKY_BLUE, bg_color=C_BG_SKY, border_color=RGBColor(0x7D, 0xD3, 0xFC), font_size=9.0, lead_size=9.5)
                     
    add_card_content(s5, Inches(0.8), CONTENT_TOP + c_h + gap, COL_LEFT_W, c_h,
                     "The Recommended Hybrid Golden Path", [
                         ("Step 1: Solidify Stage 3 Foundations:", "Complete Giannatos, Chernev Replay Training, Silman Endgames 1–3, and Woodpecker Easy 222 puzzles."),
                         ("Step 2: Yusupov Orange Tier 1 Bootcamp:", "Tackle ONLY Yusupov Tier 1 (Orange Series: 3 books + Revision/Exam) to forge unshakeable written calculation discipline."),
                         ("Step 3: Agile Master Pivot:", "Bypass 2,000+ pages of Yusupov Blue & Green. Pivot directly to Johan Hellsten's Mastering Chess Strategy and De la Villa's 100 Endgames.")
                     ], title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT, font_size=9.0, lead_size=9.5)
                     
    add_fitted_diagram(s5, "diag_hybrid_path.png", COL_RIGHT_X, CONTENT_TOP, COL_RIGHT_W, CONTENT_HEIGHT,
                       card_title="High-ROI Hybrid Path: Stage 3 -> Yusupov Orange -> Hellsten")

    # =============================================================
    # SLIDE 6: Part 1 — What an Actual Chess Coach Would Prefer
    # =============================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Real-World Coach Perspectives: Soviet 1-on-1 vs. Modern Academy", "PART 1: EXPERT VERDICT")
    add_footer(s6, 6)
    
    card_w = Inches(5.7)
    add_card_content(s6, Inches(0.8), CONTENT_TOP, card_w, CONTENT_HEIGHT,
                     "The Traditional Soviet / Performance Coach", [
                         ("Coach Profile:", "Grandmaster or International Master working 1-on-1 with an ambitious student aiming for 2000–2200+ FIDE."),
                         ("Vehement Champion of:", "Curriculum A (The 10-Book Yusupov Marathon)."),
                         ("Diagnostic Ruthlessness:", "Ruthlessly exposes every tactical defect, calculation laziness, and visualization blind spot."),
                         ("Enforced Written Variations:", "The student must write down candidate lines and opponent refutations on paper. Eliminates sloppy hand-waving."),
                         ("Targeted Remediation:", "The coach does not need to invent diagnostic tests; Yusupov's point matrix provides ready-made diagnostic data for weekly lessons."),
                         ("Key Prerequisite:", "Requires a highly disciplined, psychologically resilient student with 10–14+ hours weekly capacity.")
                     ], title_color=C_SLATE_DARK, bg_color=C_BG_LIGHT, border_color=C_BORDER, font_size=9.0, lead_size=9.5)
                     
    add_card_content(s6, Inches(6.8), CONTENT_TOP, card_w, CONTENT_HEIGHT,
                     "The Modern Academy / Group Director", [
                         ("Coach Profile:", "Director of a modern chess academy or group coaching program training diverse cohorts (600 to 2200+ Elo)."),
                         ("Resounding Champion of:", "Curriculum B (The 6-Stage Modular Ladder)."),
                         ("Universal Scalability:", "Yusupov is unusable for club players under 1500 Elo. The Modular Ladder provides seamless entry at any rating band (Stage 1 to 6)."),
                         ("Zero-Dropout Retention:", "Frequent micro-victories, bite-sized chapters, and positive reinforcement keep student attrition under 20%."),
                         ("Objective Measurable Progress:", "Woodpecker cycle times track speed; 100 Endgames drills verify technical competence; Hellsten develops strategic planning."),
                         ("Portability:", "Can be recommended to any student, parent, or adult improver immediately without custom diagnostic triage.")
                     ], title_color=C_AMBER, bg_color=C_BG_AMBER, border_color=RGBColor(0xFC, 0xD3, 0x4D), font_size=9.0, lead_size=9.5)

    # =============================================================
    # SLIDE 7: Part 2 — Curriculum A: Foundation & Phase 1 Bridge
    # =============================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Curriculum A: Infrastructure & Phase 1 Bridge (Months 1–4)", "PART 2: THE YUSUPOV MARATHON")
    add_footer(s7, 7)
    
    c_h = Inches(2.80)
    gap = Inches(0.18)
    
    add_card_content(s7, Inches(0.8), CONTENT_TOP, COL_LEFT_W, c_h,
                     "Repertoire Freeze & The 80/20 Training Split", [
                         ("Repertoire Freeze:", "Save 6–8 move minimum viable trees in ChessBase for Queen's Gambit, Caro-Kann, and Slav. Theory exploration is frozen."),
                         ("80% Effortful Calculation:", "Physical board calculation, timed problem solving, and serious 15+10 Rapid tournament-condition play."),
                         ("20% Post-Mortem Audit:", "Engine-free human post-mortem first in 'My_Games.cbh', followed by Stockfish Tactical Analysis blunder extraction.")
                     ], title_color=C_NAVY_TEAL, font_size=9.0, lead_size=9.5)
                     
    add_card_content(s7, Inches(0.8), CONTENT_TOP + c_h + gap, COL_LEFT_W, c_h,
                     "Phase 1: Tactical & Strategic Bridge (1350 -> 1550+)", [
                         ("Month 1 (Tactics):", "Giannatos Ch. 1–8 (pins, forks, double attacks) + Repertoire lock."),
                         ("Month 2 (Attacks):", "Giannatos Ch. 9–16 + Chernev Logical Chess (Games 1–12 Replay) + Silman Class E."),
                         ("Month 3 (Calculation):", "Giannatos Ch. 17–23 + Chernev (Games 13–25) + Silman Class D (opposition)."),
                         ("Month 4 (Diagnostic Gate):", "Chernev (Games 26–33) + Missed Tactics (>=90%) + Build Up 1 Ch 1 Test (>=10/20).")
                     ], title_color=C_SLATE_DARK, font_size=9.0, lead_size=9.5)
                     
    add_fitted_diagram(s7, "diag_daily_session.png", COL_RIGHT_X, CONTENT_TOP, COL_RIGHT_W, CONTENT_HEIGHT,
                       card_title="Daily 3-Block Timed Training Circuit")

    # =============================================================
    # SLIDE 8: Part 2 — Yusupov 24-Month Linear Roadmap
    # =============================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Curriculum A: The 24-Month Linear Roadmap (Orange, Blue, Green)", "PART 2: THE YUSUPOV MARATHON")
    add_footer(s8, 8)
    
    c_h = Inches(1.82)
    gap = Inches(0.16)
    
    add_card_content(s8, Inches(0.8), CONTENT_TOP, COL_LEFT_W, c_h,
                     "Tier 1: Fundamentals / Orange (Months 5–12)", [
                         ("Scope:", "Build Up 1, Boost 1, Evolution 1, Revision 1 (96 Ch, 1,152 problems)."),
                         ("Target Rating:", "1650–1950 Online / 1600–1700 FIDE."),
                         ("Focus:", "Eliminating elementary blunders; candidate-move discipline; basic endings.")
                     ], title_color=RGBColor(0xC2, 0x41, 0x0C), bg_color=C_BG_LIGHT, font_size=9.0, lead_size=9.5)
                     
    add_card_content(s8, Inches(0.8), CONTENT_TOP + c_h + gap, COL_LEFT_W, c_h,
                     "Tier 2: Beyond the Basics / Blue (Months 13–18)", [
                         ("Scope:", "Build Up 2, Boost 2, Evolution 2 (72 Chapters, 864 problems)."),
                         ("Target Rating:", "2050–2150 Online / 1850–1950 FIDE."),
                         ("Supplement:", "Jeremy Silman's 'How to Reassess Your Chess' for positional planning.")
                     ], title_color=C_NAVY_TEAL, bg_color=C_BG_SKY, font_size=9.0, lead_size=9.5)
                     
    add_card_content(s8, Inches(0.8), CONTENT_TOP + 2 * (c_h + gap), COL_LEFT_W, c_h,
                     "Tier 3: Mastery / Green (Months 19–24+)", [
                         ("Scope:", "Build Up 3, Boost 3, Evolution 3 (72 Chapters, 864 advanced problems)."),
                         ("Target Rating:", "2250–2400+ Online / 2100–2200+ FIDE."),
                         ("Outcome:", "Grandmaster prophylaxis, microscopic edge conversion, FIDE OTB play.")
                     ], title_color=RGBColor(0x15, 0x80, 0x3D), bg_color=C_BG_LIGHT, font_size=9.0, lead_size=9.5)
                     
    add_fitted_diagram(s8, "diag_yusupov_phases.png", COL_RIGHT_X, CONTENT_TOP, COL_RIGHT_W, CONTENT_HEIGHT,
                       card_title="Linear 2-Year Progression: Bridge -> Tier 1 -> Tier 2 -> Tier 3")

    # =============================================================
    # SLIDE 9: Part 2 — The Strict Chapter Execution Protocol
    # =============================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "The Soviet 4-Step Chapter Examination Protocol", "PART 2: THE YUSUPOV MARATHON")
    add_footer(s9, 9)
    
    add_card_content(s9, Inches(0.8), CONTENT_TOP, COL_LEFT_W, CONTENT_HEIGHT,
                     "Standardized Chapter Execution Rules", [
                         ("Step 1: 30-Minute Physical Board Lecture", "Set up every diagram on wooden board. Manually play through master games and variations. Never scan moves casually from the page."),
                         ("Step 2: 60-Minute 12-Problem Written Exam", "Set a 60-min timer. Hands off pieces! Write candidate variations, key moves, and opponent defensive replies down on paper."),
                         ("Step 3: Strict Soviet Grading Matrix", "Score against Yusupov's point allocation. Award ZERO points if opponent's best defensive reply was missed. Total score calculated out of 20 points."),
                         ("Step 4: The 7-Day Quarantine Retest Rule", "Score >= 10/20: Chapter passed; advance to next chapter.\nScore < 10/20: FAILED. Quarantined in 'Yusupov_Retests.cbh' for exactly 7 days. Retest requires >= 16/20 to clear."),
                         ("Zero-Compromise Standard:", "Enforces absolute intellectual honesty. Prevents the common amateur trap of 'I saw that move' after looking at the answer.")
                     ], title_color=C_SLATE_DARK, bg_color=C_BG_LIGHT, font_size=9.0, lead_size=9.5)
                     
    add_fitted_diagram(s9, "diag_chapter_protocol.png", COL_RIGHT_X, CONTENT_TOP, COL_RIGHT_W, CONTENT_HEIGHT,
                       card_title="Exam Workflow: Lecture -> Test -> Score -> Gate / Quarantine")

    # =============================================================
    # SLIDE 10: Part 2 — Daily 75–90 Minute Session Blueprint
    # =============================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "Daily 75–90 Minute Session Blueprint", "PART 2: THE YUSUPOV MARATHON")
    add_footer(s10, 10)
    
    c_h = Inches(1.82)
    gap = Inches(0.16)
    
    add_card_content(s10, Inches(0.8), CONTENT_TOP, COL_LEFT_W, c_h,
                     "Block 1: Warmup & Pattern Ignition (10 Min)", [
                         ("Activity:", "Solve 5–10 familiar tactical motifs from Woodpecker or My_Missed_Tactics.cbh."),
                         ("Environment:", "2D screen or ChessBase."),
                         ("Purpose:", "Awaken visual cortex; prime pattern recognition without calculation strain.")
                     ], title_color=C_SKY_BLUE, bg_color=C_BG_SKY, font_size=9.0, lead_size=9.5)
                     
    add_card_content(s10, Inches(0.8), CONTENT_TOP + c_h + gap, COL_LEFT_W, c_h,
                     "Block 2: Deep Calculation (45–50 Min)", [
                         ("Activity:", "Yusupov instructional lecture or 6–12 test problems under timed conditions."),
                         ("Environment:", "Physical wooden board, notebook, timer."),
                         ("Purpose:", "Maximum effortful calculation. Strict hands-off discipline; write all lines.")
                     ], title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT, font_size=9.0, lead_size=9.5)
                     
    add_card_content(s10, Inches(0.8), CONTENT_TOP + 2 * (c_h + gap), COL_LEFT_W, c_h,
                     "Block 3: Practical Play & Audit (25–30 Min)", [
                         ("Activity:", "One 15+10 Rapid game (Opening Triad) + immediate engine-free post-mortem."),
                         ("Environment:", "Lichess/Chess.com + ChessBase 'My_Games.cbh'."),
                         ("Purpose:", "Convert study into tournament reflexes; extract blunders into CBH.")
                     ], title_color=C_SLATE_DARK, bg_color=C_BG_LIGHT, font_size=9.0, lead_size=9.5)
                     
    add_fitted_diagram(s10, "diag_daily_session.png", COL_RIGHT_X, CONTENT_TOP, COL_RIGHT_W, CONTENT_HEIGHT,
                       card_title="Timed Daily Study Circuit")

    # =============================================================
    # SLIDE 11: Part 3 — Curriculum B: The 6-Stage Modular Ladder
    # =============================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Curriculum B: Universal 6-Stage Modular Continuum (0 to 2300+ Elo)", "PART 3: THE MODULAR LADDER")
    add_footer(s11, 11)
    
    add_card_content(s11, Inches(0.8), CONTENT_TOP, COL_LEFT_W, CONTENT_HEIGHT,
                     "The Architecture of Skill Decoupling", [
                         ("Stage 1 (0–800): Absolute Beginner", "Board literacy, coordinate notation, basic mating nets (The Steps Method: Step 1, Polgár 5334)."),
                         ("Stage 2 (800–1200): Developing Player", "2-move tactical motifs, opening principles, stop 1-move blunders (Giannatos, Seirawan)."),
                         ("★ Stage 3 (1200–1500): Intermediate Club Player", "Game flow, essential endgames, Woodpecker Easy, Opening Triad. [PERSONAL ENTRY POINT]"),
                         ("Stage 4 (1500–1800): Strong Club Competitor", "Positional imbalances, 100 theoretical endgames, Woodpecker Intermediate (Stean, Silman, De la Villa)."),
                         ("Stage 5 (1800–2100+): Advanced Tournament", "Deep calculation, prophylaxis, tournament psychology (Hellsten Mastering Chess Strategy, Axel Smith)."),
                         ("Stage 6 (2100–2300+): Master Candidate", "Elite dynamic balance, complex non-standard endgames (Gelfand, Dvoretsky, Classics).")
                     ], title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT, font_size=9.0, lead_size=9.5)
                     
    add_fitted_diagram(s11, "diag_modular_ladder.png", COL_RIGHT_X, CONTENT_TOP, COL_RIGHT_W, CONTENT_HEIGHT,
                       card_title="Tier I (0–1500) & Tier II (1500–2300+) Modular Architecture")

    # =============================================================
    # SLIDE 12: Part 3 — Stage 3: Intermediate Club Player [MY ENTRY POINT]
    # =============================================================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "Stage 3 Deep Dive: The Personal Launchpad (1200–1500 Elo)", "PART 3: THE MODULAR LADDER")
    add_footer(s12, 12)
    
    card_w = Inches(5.7)
    add_card_content(s12, Inches(0.8), CONTENT_TOP, card_w, CONTENT_HEIGHT,
                     "★ STAGE 3 CURRICULUM CORE (1350 ELO LAUNCHPAD)", [
                         ("Core Literature & Resources:", "• Irving Chernev, 'Logical Chess: Move by Move' (33 games studied via ChessBase Replay Training: guess every move before revealing master text).\n• Jeremy Silman, 'Complete Endgame Course' (Parts 1–3: Class E, Class D, Class C).\n• Axel Smith & Hans Tikkanen, 'The Woodpecker Method' (Easy Section: 222 curated puzzles executed across 4–5 accelerating cycles)."),
                         ("Pedagogical Target:", "Overcoming tactical blindness under time pressure; developing structured middlegame plans; mastering essential King & Pawn endgames."),
                         ("Cognitive Efficiency:", "Bypasses the harsh failure loops of Yusupov; provides high-frequency positive reinforcement and automated tactical reflexes.")
                     ], title_color=C_NAVY_TEAL, bg_color=C_BG_SKY, border_color=RGBColor(0x93, 0xC5, 0xFD), font_size=9.0, lead_size=9.5)
                     
    add_card_content(s12, Inches(6.8), CONTENT_TOP, card_w, CONTENT_HEIGHT,
                     "OPENING INTEGRATION & GRADUATION CRITERIA", [
                         ("Opening Triad Structural Integration:", "• White: Queen's Gambit (1.d4 d5 2.c4) — master Exchange Variation & Carlsbad minority attack.\n• Black vs 1.e4: Caro-Kann (1.e4 c6) — master Classical 4...Bf5 & Advance 3...Bf5 setups.\n• Black vs 1.d4: Slav Defense (1.d4 d5 2.c4 c6) — solid c6/d5 spine, active ...Bf5/...Bg4."),
                         ("Core Competencies & Graduation Criteria:", "1. Explain strategic plans for both sides in open/semi-open games.\n2. Flawless execution of opposition, triangulation, key squares, and the Rule of the Square in pawn endings.\n3. Complete Cycle 4 of 222 Woodpecker Easy puzzles in < 120 minutes with >= 95% accuracy.\n4. Maintain a stable 1500+ Rapid rating across 50 consecutive games.")
                     ], title_color=C_SLATE_DARK, bg_color=C_BG_LIGHT, border_color=C_BORDER, font_size=9.0, lead_size=9.5)

    # =============================================================
    # SLIDE 13: Part 3 — Stages 4, 5 & 6: The Path to Master
    # =============================================================
    s13 = prs.slides.add_slide(blank_layout)
    add_header(s13, "Stages 4, 5 & 6: Advanced Strategy, Prophylaxis & Elite Endgames", "PART 3: THE MODULAR LADDER")
    add_footer(s13, 13)
    
    c_w = Inches(3.7)
    gap = Inches(0.3)
    
    add_card_content(s13, Inches(0.8), CONTENT_TOP, c_w, CONTENT_HEIGHT,
                     "Stage 4: Strong Club (1500–1800)", [
                         ("Target Audience:", "Club competitors moving from tactical skirmishes to coherent positional strategy."),
                         ("Core Texts:", "• Michael Stean, 'Simple Chess' (outposts, weak pawns, open files)\n• Jeremy Silman, 'How to Reassess Your Chess (4th Ed)' (imbalance theory)\n• Jesús de la Villa, '100 Endgames You Must Know'\n• Woodpecker Intermediate (760 puzzles)."),
                         ("Graduation Criteria:", "Mastery of Lucena, Philidor, Vancura; minority attack execution; >=90% score on 100 Endgames tests.")
                     ], title_color=C_NAVY_TEAL, bg_color=C_BG_LIGHT, font_size=8.5, lead_size=9.0)
                     
    add_card_content(s13, Inches(0.8) + c_w + gap, CONTENT_TOP, c_w, CONTENT_HEIGHT,
                     "Stage 5: Tournament (1800–2100+)", [
                         ("Target Audience:", "Advanced competitors pursuing expert strength and national/FIDE master titles."),
                         ("Core Texts:", "• Johan Hellsten, 'Mastering Chess Strategy' (the 400-page modern Soviet replacement)\n• Axel Smith, 'Pump Up Your Rating' (calculation trees, Woodpecker discipline)."),
                         ("Graduation Criteria:", "Habitual prophylactic thinking ('What does my opponent want?'); structured candidate move trees; FIDE Swiss performance >= 2000.")
                     ], title_color=C_SLATE_DARK, bg_color=C_BG_LIGHT, font_size=8.5, lead_size=9.0)
                     
    add_card_content(s13, Inches(0.8) + 2*(c_w + gap), CONTENT_TOP, c_w, CONTENT_HEIGHT,
                     "Stage 6: Master (2100–2300+)", [
                         ("Target Audience:", "Master candidates, FIDE Masters, and elite tournament competitors."),
                         ("Core Texts:", "• Boris Gelfand, 'Positional Decision Making' & 'Dynamic Decision Making'\n• Mark Dvoretsky, 'Dvoretsky's Endgame Manual'\n• Classics: Zurich 1953 (Bronstein), My 60 Memorable Games (Fischer)."),
                         ("Graduation Criteria:", "Elite intuition in complex multi-piece endgames; official FIDE rating of 2200–2300+.")
                     ], title_color=C_AMBER, bg_color=C_BG_AMBER, border_color=RGBColor(0xFC, 0xD3, 0x4D), font_size=8.5, lead_size=9.0)

    # =============================================================
    # SLIDE 14: Part 3 — Weekly Modular Training Schedule Circuit
    # =============================================================
    s14 = prs.slides.add_slide(blank_layout)
    add_header(s14, "Weekly 6-Day Modular Schedule Circuit", "PART 3: THE MODULAR LADDER")
    add_footer(s14, 14)
    
    tbl_shape = s14.shapes.add_table(8, 3, Inches(0.8), CONTENT_TOP, COL_LEFT_W, CONTENT_HEIGHT)
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(1.1)
    tbl.columns[1].width = Inches(1.3)
    tbl.columns[2].width = Inches(3.3)
    
    sched_headers = ["Day", "Focus Area", "Core Activity & Methodology"]
    sched_data = [
        ("Monday", "Tactics Speed", "75m Woodpecker cycle (Easy 222 / Inter 760). Log missed shots in CBH."),
        ("Tuesday", "Strategy", "80m Simple Chess or Hellsten on physical board. Solve exercises."),
        ("Wednesday", "Endgames", "75m De la Villa 100 Endgames or Silman. Spar vs Stockfish level 6."),
        ("Thursday", "Game Flow", "80m Chernev or Zurich 1953 via ChessBase Replay Training (guess moves)."),
        ("Friday", "Tactics & Play", "85m Woodpecker speed solving + 1x 15+10 Rapid game (Opening Triad)."),
        ("Saturday", "Classical Match", "90–120m Long game (30+20 or 45+15). Deep engine-free post-mortem."),
        ("Sunday", "Active Rest", "0–30m Rest day. Culture, master broadcasts. Backup ChessBase DBs.")
    ]
    for c_idx, h_text in enumerate(sched_headers):
        cell = tbl.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_SLATE_DARK
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        r = p.add_run()
        r.text = h_text
        r.font.name = FONT_FAMILY
        r.font.size = Pt(9.5)
        r.font.bold = True
        r.font.color.rgb = C_WHITE
        
    for r_idx, (d, fa, act) in enumerate(sched_data):
        row_idx = r_idx + 1
        bg = C_BG_LIGHT if r_idx % 2 == 1 else C_WHITE
        for c_idx, val in enumerate([d, fa, act]):
            cell = tbl.cell(row_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            r = p.add_run()
            r.text = val
            r.font.name = FONT_FAMILY
            r.font.size = Pt(8.5)
            r.font.bold = (c_idx < 2)
            r.font.color.rgb = C_SLATE_DARK if c_idx < 2 else C_BODY
            
    add_fitted_diagram(s14, "diag_weekly_schedule.png", COL_RIGHT_X, CONTENT_TOP, COL_RIGHT_W, CONTENT_HEIGHT,
                       card_title="Modular 6-Day Weekly Training Loop")

    # =============================================================
    # SLIDE 15: Part 4 — Decision Checklist & Personal Selection Matrix
    # =============================================================
    s15 = prs.slides.add_slide(blank_layout)
    add_header(s15, "Personal Decision Checklist & Selection Logic", "PART 4: DECISION MATRIX")
    add_footer(s15, 15)
    
    tbl_shape = s15.shapes.add_table(6, 3, Inches(0.8), CONTENT_TOP, COL_LEFT_W, CONTENT_HEIGHT)
    tbl = tbl_shape.table
    tbl.columns[0].width = Inches(1.7)
    tbl.columns[1].width = Inches(2.0)
    tbl.columns[2].width = Inches(2.0)
    
    dec_headers = ["Assessment Factor", "Yusupov Marathon Profile", "Modular Ladder Profile"]
    dec_data = [
        ("Weekly Capacity", "10–14+ Hours / Week required", "6–8 Hours / Week sustainable"),
        ("Exam Grading Tolerance", "High: Motivated by 10/20 gates", "High: Thrives on Woodpecker speed"),
        ("Coaching Portability", "Personal grind only (1500+)", "Universal roadmap (0 to 2300+)"),
        ("Target Timeline", "24–36 Months deep classical", "12–18 Months agile fast-track"),
        ("Burnout Resistance", "High tolerance for 4/20 failures", "Flourishes on varied disciplines")
    ]
    for c_idx, h_text in enumerate(dec_headers):
        cell = tbl.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = C_SLATE_DARK
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        r = p.add_run()
        r.text = h_text
        r.font.name = FONT_FAMILY
        r.font.size = Pt(9.5)
        r.font.bold = True
        r.font.color.rgb = C_WHITE
        
    for r_idx, (f, yp, mp) in enumerate(dec_data):
        row_idx = r_idx + 1
        bg = C_BG_LIGHT if r_idx % 2 == 1 else C_WHITE
        for c_idx, val in enumerate([f, yp, mp]):
            cell = tbl.cell(row_idx, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]
            r = p.add_run()
            r.text = val
            r.font.name = FONT_FAMILY
            r.font.size = Pt(8.5)
            r.font.bold = (c_idx == 0)
            r.font.color.rgb = C_SLATE_DARK if c_idx == 0 else C_BODY
            
    add_fitted_diagram(s15, "diag_decision_tree.png", COL_RIGHT_X, CONTENT_TOP, COL_RIGHT_W, CONTENT_HEIGHT,
                       card_title="Curriculum Selection Decision Logic")

    # =============================================================
    # SLIDE 16: Summary & Execution Blueprint (Dark Slate Theme)
    # =============================================================
    s16 = prs.slides.add_slide(blank_layout)
    bg16 = s16.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg16.fill.solid()
    bg16.fill.fore_color.rgb = C_SLATE_DARK
    bg16.line.fill.background()
    remove_shadow(bg16)
    
    tb16 = s16.shapes.add_textbox(Inches(0.8), Inches(0.32), Inches(11.733), Inches(0.85))
    tf16 = tb16.text_frame
    p0 = tf16.paragraphs[0]
    p0.space_after = Pt(2)
    r0 = p0.add_run()
    r0.text = "STRATEGIC EXECUTION BLUEPRINT"
    r0.font.name = FONT_FAMILY
    r0.font.size = Pt(10)
    r0.font.bold = True
    r0.font.color.rgb = RGBColor(0x38, 0xBD, 0xF8)
    
    p1 = tf16.add_paragraph()
    r1 = p1.add_run()
    r1.text = "Immediate 30-Day Launch Action Items"
    r1.font.name = FONT_FAMILY
    r1.font.size = Pt(20)
    r1.font.bold = True
    r1.font.color.rgb = C_WHITE
    
    card_w = Inches(2.7)
    card_gap = Inches(0.3)
    start_x = Inches(0.8)
    
    action_items = [
        ("01 | HARDWARE & SOFTWARE", [
            ("Physical Board:", "Staunton #5/#6 wooden board on desk."),
            ("ChessBase:", "Initialize 5-DB architecture suite."),
            ("Opening Trees:", "Save 6–8 move MVTs for QG, Caro, Slav.")
        ]),
        ("02 | TRACK COMMITMENT", [
            ("Selected Track:", "Curriculum B or Hybrid Golden Path."),
            ("Entry Point:", "Stage 3 (Intermediate, 1200–1500)."),
            ("Weekly Target:", "8.0 Hours / Week across 6 days.")
        ]),
        ("03 | FIRST 30-DAY MILESTONE", [
            ("Tactics:", "Giannatos Ch. 1–8 (core vocabulary)."),
            ("Woodpecker:", "Finish Cycle 1 Easy (222 puzzles)."),
            ("Rapid Play:", "15+10 games; engine-free post-mortem.")
        ]),
        ("04 | CARDINAL TRAINING RULES", [
            ("Strict No-Touch:", "Never touch pieces until lines written."),
            ("Zero Engine:", "No engine during game or first review."),
            ("Error Extraction:", "Every tactical mistake logged in CBH.")
        ])
    ]
    
    for i, (title, points) in enumerate(action_items):
        x = start_x + i * (card_w + card_gap)
        card = s16.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, Inches(1.35), card_w, Inches(5.45))
        card.fill.solid()
        card.fill.fore_color.rgb = RGBColor(0x0F, 0x17, 0x2A)
        card.line.color.rgb = RGBColor(0x33, 0x41, 0x55)
        card.line.width = Pt(1.0)
        remove_shadow(card)
        
        tb = s16.shapes.add_textbox(x + Inches(0.18), Inches(1.50), card_w - Inches(0.36), Inches(5.1))
        tf = tb.text_frame
        tf.word_wrap = True
        
        p = tf.paragraphs[0]
        p.space_after = Pt(8)
        r = p.add_run()
        r.text = title
        r.font.name = FONT_FAMILY
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x38, 0xBD, 0xF8)
        
        for k, v in points:
            p = tf.add_paragraph()
            p.space_after = Pt(6)
            rk = p.add_run()
            rk.text = k + " "
            rk.font.name = FONT_FAMILY
            rk.font.size = Pt(9.5)
            rk.font.bold = True
            rk.font.color.rgb = C_WHITE
            
            rv = p.add_run()
            rv.text = v
            rv.font.name = FONT_FAMILY
            rv.font.size = Pt(9.0)
            rv.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)
            
    tb_foot = s16.shapes.add_textbox(Inches(0.8), Inches(7.08), Inches(11.733), Inches(0.28))
    tf_foot = tb_foot.text_frame
    p_foot = tf_foot.paragraphs[0]
    r_foot = p_foot.add_run()
    r_foot.text = "Chess Mastery Blueprint  |  16 of 16 Slides  |  Consolas Monospace Edition"
    r_foot.font.name = FONT_FAMILY
    r_foot.font.size = Pt(8.5)
    r_foot.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    # Save presentation
    output_path = os.path.join("docs", "curriculum", "Chess_Curriculum_Comparison.pptx")
    prs.save(output_path)
    print(f"Successfully generated presentation at: {os.path.abspath(output_path)}")

if __name__ == "__main__":
    build_presentation()
