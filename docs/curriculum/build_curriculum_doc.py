import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

DOCX_OUT = r"docs\curriculum\Chess_Curriculum_Comparison.docx"
DIAG_DIR = r"docs\curriculum\diagrams"

def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def set_cell_borders(cell, top="CBD5E1", bottom="CBD5E1", left="CBD5E1", right="CBD5E1", sz="4"):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{top}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{left}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{bottom}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{right}"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)

def add_p(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.name = "Consolas"
    run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    return p

def add_bullet(doc, lead, text):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    if lead:
        r_lead = p.add_run(lead + ": ")
        r_lead.font.name = "Consolas"
        r_lead.font.size = Pt(10)
        r_lead.font.bold = True
        r_lead.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)
    r_text = p.add_run(text)
    r_text.font.name = "Consolas"
    r_text.font.size = Pt(10)
    r_text.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    return p

def add_callout(doc, title, bullets, hex_bg="F8FAFC", hex_border="CBD5E1"):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl.columns[0].width = Inches(6.5)
    
    cell = tbl.cell(0, 0)
    set_cell_background(cell, hex_bg)
    set_cell_margins(cell, top=120, bottom=120, left=180, right=180)
    set_cell_borders(cell, top=hex_border, bottom=hex_border, left=hex_border, right=hex_border, sz="4")
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(title)
    run.font.name = "Consolas"
    run.font.size = Pt(10.5)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x0F, 0x4C, 0x81)
    
    for lead, text in bullets:
        bp = cell.add_paragraph()
        bp.paragraph_format.space_before = Pt(2)
        bp.paragraph_format.space_after = Pt(3)
        bp.paragraph_format.line_spacing = 1.15
        bp.paragraph_format.left_indent = Inches(0.2)
        
        r_bullet = bp.add_run("• ")
        r_bullet.font.name = "Consolas"
        r_bullet.font.size = Pt(9.5)
        r_bullet.font.bold = True
        r_bullet.font.color.rgb = RGBColor(0x0F, 0x4C, 0x81)
        
        if lead:
            r_lead = bp.add_run(lead + ": ")
            r_lead.font.name = "Consolas"
            r_lead.font.size = Pt(9.5)
            r_lead.font.bold = True
            r_lead.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)
            
        r_text = bp.add_run(text)
        r_text.font.name = "Consolas"
        r_text.font.size = Pt(9.5)
        r_text.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
        
    p_end = doc.add_paragraph()
    p_end.paragraph_format.space_before = Pt(0)
    p_end.paragraph_format.space_after = Pt(4)

def add_diagram(doc, filename, caption=None, width_in=6.2):
    path = os.path.join(DIAG_DIR, filename)
    if os.path.exists(path):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run()
        run.add_picture(path, width=Inches(width_in))
        
        if caption:
            cp = doc.add_paragraph()
            cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            cp.paragraph_format.space_before = Pt(2)
            cp.paragraph_format.space_after = Pt(8)
            crun = cp.add_run(f"Figure: {caption}")
            crun.font.name = "Consolas"
            crun.font.size = Pt(8.5)
            crun.font.italic = True
            crun.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

def build_table(doc, headers, data, col_widths):
    tbl = doc.add_table(rows=len(data) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    
    # Header Row
    hdr_cells = tbl.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].width = col_widths[i]
        set_cell_background(hdr_cells[i], "1E293B")
        set_cell_margins(hdr_cells[i], top=100, bottom=100, left=140, right=140)
        set_cell_borders(hdr_cells[i], top="1E293B", bottom="0F4C81", left="1E293B", right="1E293B", sz="4")
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(title)
        run.font.name = "Consolas"
        run.font.size = Pt(9.5)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        
    # Data Rows
    for row_idx, row_vals in enumerate(data):
        row_cells = tbl.rows[row_idx + 1].cells
        bg_color = "F8FAFC" if row_idx % 2 == 1 else "FFFFFF"
        for col_idx in range(len(headers)):
            cell = row_cells[col_idx]
            cell.width = col_widths[col_idx]
            set_cell_background(cell, bg_color)
            set_cell_margins(cell, top=80, bottom=80, left=140, right=140)
            set_cell_borders(cell, top="CBD5E1", bottom="CBD5E1", left="CBD5E1", right="CBD5E1", sz="4")
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            run = p.add_run(row_vals[col_idx])
            run.font.name = "Consolas"
            run.font.size = Pt(9.0)
            if col_idx == 0:
                run.font.bold = True
                run.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
            else:
                run.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
                
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def generate_full_document():
    doc = docx.Document()
    
    # Page setup: Letter, 1-inch margins
    for sec in doc.sections:
        sec.top_margin = Inches(1.0)
        sec.bottom_margin = Inches(1.0)
        sec.left_margin = Inches(1.0)
        sec.right_margin = Inches(1.0)
        sec.page_width = Inches(8.5)
        sec.page_height = Inches(11.0)
        
        hp = sec.header.paragraphs[0]
        hp.text = "Chess Mastery Architecture | Yusupov 10-Book Marathon vs. 6-Stage Modular Ladder"
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.runs[0]
        hrun.font.name = "Consolas"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
        
        fp = sec.footer.paragraphs[0]
        fp.text = "Consolas Monospace Edition  |  Confidential Study Reference  |  Target: 1350 -> 2100+ Elo"
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        frun = fp.runs[0]
        frun.font.name = "Consolas"
        frun.font.size = Pt(8.5)
        frun.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    # Styles
    styles = doc.styles
    normal = styles['Normal']
    normal.font.name = 'Consolas'
    normal.font.size = Pt(10)
    normal.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)
    normal.paragraph_format.line_spacing = 1.15
    normal.paragraph_format.space_after = Pt(4)
    normal.paragraph_format.space_before = Pt(0)
    
    h1 = styles['Heading 1']
    h1.font.name = 'Consolas'
    h1.font.size = Pt(15)
    h1.font.bold = True
    h1.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    h1.paragraph_format.space_before = Pt(14)
    h1.paragraph_format.space_after = Pt(6)
    h1.paragraph_format.keep_with_next = True
    
    h2 = styles['Heading 2']
    h2.font.name = 'Consolas'
    h2.font.size = Pt(12)
    h2.font.bold = True
    h2.font.color.rgb = RGBColor(0x0F, 0x4C, 0x81)
    h2.paragraph_format.space_before = Pt(10)
    h2.paragraph_format.space_after = Pt(4)
    h2.paragraph_format.keep_with_next = True
    
    h3 = styles['Heading 3']
    h3.font.name = 'Consolas'
    h3.font.size = Pt(10.5)
    h3.font.bold = True
    h3.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    h3.paragraph_format.space_before = Pt(8)
    h3.paragraph_format.space_after = Pt(3)
    h3.paragraph_format.keep_with_next = True

    # ==========================================
    # TITLE BLOCK & METADATA
    # ==========================================
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(2)
    r_title = p_title.add_run("Chess Mastery Curriculum: The 10-Book Artur Yusupov Marathon vs. The 6-Stage Modular Ladder")
    r_title.font.name = "Consolas"
    r_title.font.size = Pt(18)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    
    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(10)
    r_sub = p_sub.add_run("Complete Curriculum Architectures, In-Depth Evaluation & Execution Roadmap (1350 to 2100+ Elo)")
    r_sub.font.name = "Consolas"
    r_sub.font.size = Pt(11)
    r_sub.font.bold = True
    r_sub.font.color.rgb = RGBColor(0x0F, 0x4C, 0x81)
    
    # Metadata Box
    add_callout(doc, "CURRICULUM SPECIFICATIONS & PARAMETERS", [
        ("Architecture", "Sequential 4-Part Structure (Curriculum A -> Curriculum B -> In-Depth Comparison -> Execution Blueprint)"),
        ("Target Audience", "Serious Adult Improver (1350 Elo Current Base -> 2100+ Master Horizon)"),
        ("Primary Inclination", "Complete 10-Book Artur Yusupov Syllabus (All Orange, Blue, Green volumes included)"),
        ("Comparison Scenarios", "Dual-Scenario Analysis: (1) Solo Self-Study Perspective, (2) Coach & Academy Perspective"),
        ("Formatting Standard", "Consolas Monospace Typography, Bullet Pointers, Embedded Mermaid Architectural Diagrams"),
    ], hex_bg="F8FAFC", hex_border="CBD5E1")

    # ==========================================
    # BASELINE SETUP SUMMARY
    # ==========================================
    doc.add_heading("Baseline Setup Summary: Infrastructure & Opening Triad", level=2)
    add_p(doc, "Both curricula operate upon an identical, disciplined technical foundation to guarantee reproducible results and eliminate software crutches:")
    
    add_bullet(doc, "Strict Physical Board Discipline", "All primary tactical solving, strategic lectures, and calculation drills occur on a full-sized wooden tournament board (Staunton #5/#6). Strict no-touch rule: candidate lines must be calculated to conclusion and written in a notebook before touching any physical piece.")
    add_bullet(doc, "ChessBase 5-Database Suite", "Personal data is strictly compartmentalized across 5 databases: (1) 'My_Games.cbh' for personal 15+10 Rapid & classical games with human post-mortems; (2) 'Repertoire_White.cbh' for Queen's Gambit trees; (3) 'Repertoire_Black.cbh' for Caro-Kann & Slav structures; (4) 'My_Missed_Tactics.cbh' for spaced-repetition blunder re-solving; and (5) 'Yusupov_Retests.cbh' for quarantined exam re-tests.")
    add_bullet(doc, "Classical Opening Triad (6-8 Move MVTs)", "Opening study is frozen at 6-8 move minimum viable trees to avoid theory rabbit holes: (1) White: Queen's Gambit (1.d4 d5 2.c4) for classical central control; (2) Black vs 1.e4: Caro-Kann (1.e4 c6 2.d4 d5) for solid pawn structure; (3) Black vs 1.d4/1.c4/1.Nf3: Slav Defense (1.d4 d5 2.c4 c6) harmonizing seamlessly with the Caro-Kann pawn spine.")
    
    add_diagram(doc, "diag_baseline.png", "Active-Learning Technical Foundation (Board, Databases & Opening Triad)")

    doc.add_page_break()

    # ==========================================
    # PART 1: CURRICULUM A (YUSUPOV MARATHON)
    # ==========================================
    doc.add_heading("PART 1: Curriculum A — The Complete 10-Book Artur Yusupov Marathon", level=1)
    add_p(doc, "Curriculum A is the world-renowned 10-volume training course authored by GM Artur Yusupov. Rooted in the legendary Soviet coaching lineage of Mark Dvoretsky, it transforms chess study into an exact, unforgiving diagnostic science.")
    
    doc.add_heading("1. Pedagogical Roots & Core Philosophy", level=2)
    add_bullet(doc, "Soviet Dvoretsky Methodology", "Distills elite Soviet training methods into a structured, written examination syllabus that systematically tests and patches all chess deficiencies.")
    add_bullet(doc, "Absolute Intellectual Honesty", "Eliminates amateur hand-waving ('I would have seen that move'). Every exercise requires calculating the opponent's best defensive replies down to move 4-6.")
    add_bullet(doc, "Pass/Fail Diagnostic Gates", "Each chapter concludes with a 12-problem test scored out of 20 points. Students either master the material (pass) or face mandatory quarantine remediation.")
    add_bullet(doc, "Holistic Chess Integration", "Tactics, positional play, strategy, and endgames are intertwined throughout each book rather than studied as isolated subjects.")

    doc.add_heading("2. The 10-Volume Syllabus Architecture (4 Progressive Phases)", level=2)
    add_p(doc, "The curriculum spans 10 comprehensive volumes, 216 instructional chapters, and 2,592 deeply annotated test problems divided into 4 chronological phases:")
    
    add_bullet(doc, "Phase 1: The 4-Month Bridge (Months 1-4 | 1350 -> 1550+ Elo)", "Crucial prerequisite phase for a 1350 Elo learner to prevent immediate failure. Combines Peter Giannatos's 'Everyone's First Chess Workbook' (Ch 1-23), Irving Chernev's 'Logical Chess' (Games 1-33 via ChessBase Replay Training), and Jeremy Silman's 'Complete Endgame Course' (Parts 2-3: Class E & D). Concludes with passing Chapter 1 of Yusupov Build Up 1 (>=10/20).")
    add_bullet(doc, "Phase 2: Tier 1 Fundamentals — Orange Series (Months 5-12 | Target: 1650-1950 Online / 1600-1700 FIDE)", "Books 1-4: (1) 'Build Up Your Chess 1: The Fundamentals', (2) 'Boost Your Chess 1: The Fundamentals', (3) 'Chess Evolution 1: The Fundamentals', and (4) 'Revision & Exam 1'. Total: 96 chapters, 1,152 exercises. Focus: Basic tactical motifs, simple positional play, and fundamental king and pawn endings.")
    add_bullet(doc, "Phase 3: Tier 2 Beyond the Basics — Blue Series (Months 13-18 | Target: 2050-2150 Online / 1850-1950 FIDE)", "Books 5-7: (5) 'Build Up Your Chess 2: Beyond the Basics', (6) 'Boost Your Chess 2: Beyond the Basics', and (7) 'Chess Evolution 2: Beyond the Basics'. Supplemented by Jeremy Silman's 'How to Reassess Your Chess (4th Ed)'. Total: 72 chapters, 864 exercises. Focus: Dynamic piece play, complex tactical combinations, and theoretical rook and minor-piece endgames.")
    add_bullet(doc, "Phase 4: Tier 3 Mastery — Green Series (Months 19-24+ | Target: 2250-2400+ Online / 2100-2200+ FIDE)", "Books 8-10: (8) 'Build Up Your Chess 3: Mastery', (9) 'Boost Your Chess 3: Mastery', and (10) 'Chess Evolution 3: Mastery'. Total: 72 chapters, 864 exercises. Focus: Grandmaster-level prophylaxis, microscopic positional advantages, complex conversion, and competitive FIDE OTB tournament play.")

    add_diagram(doc, "diag_yusupov_phases.png", "Curriculum A: 24-Month 10-Book Linear Roadmap (Bridge -> Orange -> Blue -> Green)")

    doc.add_heading("3. The Standardized 4-Step Chapter Examination Protocol", level=2)
    add_p(doc, "Every single chapter across all 10 volumes must be executed under strict laboratory conditions:")
    
    add_bullet(doc, "Step 1: 30-Minute Physical Board Lecture", "Set up every diagram position on the Staunton board. Manually play through master games and sample variations. Never scan moves casually from the printed page.")
    add_bullet(doc, "Step 2: 60-Minute 12-Problem Written Exam", "Set a 60-minute countdown timer. Hands off pieces! Write complete candidate variations, key moves, and the opponent's best defensive refutations in a physical notebook.")
    add_bullet(doc, "Step 3: Strict Soviet Grading Matrix", "Score against Yusupov's point rubric. Zero credit is awarded if the opponent's best defensive reply was overlooked, regardless of whether the first move was correct.")
    add_bullet(doc, "Step 4: The 7-Day Quarantine Retest Rule", "Score >= 10/20 points: Chapter is passed; proceed to the next lesson. Score < 10/20 points: FAILED. Quarantined in 'Yusupov_Retests.cbh' for exactly 7 days. Retest requires >= 16/20 to clear.")

    add_diagram(doc, "diag_chapter_protocol.png", "The Standardized 4-Step Chapter Examination & Quarantine Protocol")

    doc.add_heading("4. Daily 75-90 Minute Training Session Blueprint", level=2)
    add_p(doc, "Daily study follows an uncompromising 3-block timed circuit governed by the 80/20 training rule:")
    
    add_bullet(doc, "Block 1: Warmup & Pattern Ignition (10 Min)", "Solve 5-10 familiar speed puzzles from Woodpecker or 'My_Missed_Tactics.cbh' on screen to activate visual cortex.")
    add_bullet(doc, "Block 2: Deep Effortful Calculation (45-50 Min)", "Yusupov master lecture replay or 6-12 test problems executed on the physical wooden board. Strict no-touch rule; all variations written down.")
    add_bullet(doc, "Block 3: Practical Play & Human Audit (25-30 Min)", "One 15+10 Rapid game strictly adhering to the Opening Triad, followed immediately by an engine-free post-mortem audit and blunder extraction into ChessBase.")
    add_bullet(doc, "The Enforced 80/20 Training Split", "80% of total weekly hours are dedicated to active calculation and game play; exactly 20% to engine-free review and blunder logging.")

    add_diagram(doc, "diag_daily_session.png", "Daily 75-90 Minute Active Training Circuit")

    doc.add_page_break()

    # ==========================================
    # PART 2: CURRICULUM B (MODULAR LADDER)
    # ==========================================
    doc.add_heading("PART 2: Curriculum B — The Modern 6-Stage Modular Ladder", level=1)
    add_p(doc, "Curriculum B is a modern, decoupled chess curriculum spanning from absolute beginner (0 Elo) to FIDE Master level (2300+ Elo). It leverages cognitive science, spaced repetition, and targeted skill decoupling.")

    doc.add_heading("1. Pedagogical Roots & Decoupled Skill Mastery", level=2)
    add_bullet(doc, "Cognitive Science Driven", "Decouples tactical pattern recognition, strategic planning, and theoretical endgame technique so each skill is trained via its optimal learning mechanism.")
    add_bullet(doc, "Spaced-Repetition Automation", "Utilizes 'The Woodpecker Method' to cycle tactical sets with accelerating speed, burning tactical motifs into subconscious sub-5-second reflex memory.")
    add_bullet(doc, "Universal Scalability", "Any student (from complete beginner to advanced master candidate) plugs into their exact rating stage without prerequisite bottlenecks.")
    add_bullet(doc, "High-Frequency Micro-Wins", "Bite-sized chapters and progressive cycles deliver consistent psychological momentum, keeping student dropout rates below 20%.")

    doc.add_heading("2. The 6 Modular Stages (0 to 2300+ Elo)", level=2)
    add_p(doc, "The 6 stages provide a complete continuum, with Stage 3 representing the personal launchpad for a 1350 Elo improver:")

    add_bullet(doc, "Stage 1: Absolute Beginner (0-800 Elo)", "Literature: 'The Steps Method: Step 1' (Brunia & van Wijgerden) + 'Chess: 5334 Problems' (László Polgár - Mate-in-1 section). Focus: Board literacy, legal moves, check vs checkmate, basic mating nets (Ladder, K+Q, K+R).")
    add_bullet(doc, "Stage 2: Developing Player (800-1200 Elo)", "Literature: 'Everyone's First Chess Workbook' (Peter Giannatos) + 'Winning Chess Strategies' & 'Winning Chess Openings' (Yasser Seirawan). Focus: 2-move tactics (forks, pins, skewers, removing guards), opening principles, center control.")
    add_bullet(doc, "Stage 3: Intermediate Club Player (1200-1500 Elo) [PERSONAL ENTRY POINT]", "Literature: 'Logical Chess: Move by Move' (Irving Chernev via ChessBase Replay), 'Complete Endgame Course' (Jeremy Silman - Parts 1-3), and 'The Woodpecker Method' (Smith & Tikkanen - Easy Section: 222 puzzles across 4-5 cycles). Integration: Opening Triad 6-8 move trees locked. Focus: Tactical pattern automation, basic pawn endings, coherent middlegame plans.")
    add_bullet(doc, "Stage 4: Strong Club Competitor (1500-1800 Elo)", "Literature: 'Simple Chess' (Michael Stean) -> 'How to Reassess Your Chess (4th Ed)' (Jeremy Silman) + '100 Endgames You Must Know' (Jesús de la Villa) + 'The Woodpecker Method' (Intermediate: 760 puzzles). Focus: Static vs dynamic imbalances, outposts, Lucena, Philidor, Vancura endings.")
    add_bullet(doc, "Stage 5: Advanced Tournament Player (1800-2100+ Elo)", "Literature: 'Mastering Chess Strategy' (Johan Hellsten) + 'Pump Up Your Rating' (Axel Smith) + De la Villa mastery. Focus: Habitual prophylaxis ('what does opponent want?'), structured candidate move trees, complex conversion.")
    add_bullet(doc, "Stage 6: Master Candidate (2100-2300+ Elo)", "Literature: 'Positional Decision Making' & 'Dynamic Decision Making' (Boris Gelfand) + 'Dvoretsky's Endgame Manual' (Mark Dvoretsky) + Classics (Zurich 1953, Fischer 60 Memorable Games). Focus: Grandmaster dynamic intuition, deep non-standard endgames.")

    add_diagram(doc, "diag_modular_ladder.png", "The 6-Stage Modular Ladder Architecture (Novice to Master Candidate)")

    doc.add_heading("3. Weekly 6-Day Modular Schedule Circuit", level=2)
    add_p(doc, "Students in Curriculum B train across dedicated modular days to prevent cognitive fatigue and ensure balanced skill development:")
    
    weekly_data = [
        ("Monday", "Tactics Speed (Woodpecker)", "75m: Timed solving of Woodpecker sets (Easy 222 or Inter 760). Log all missed shots into 'My_Missed_Tactics.cbh'."),
        ("Tuesday", "Strategy & Positional Play", "80m: Study 1 chapter of Stean's 'Simple Chess' or Hellsten's 'Mastering Chess Strategy' on physical wooden board."),
        ("Wednesday", "Theoretical Endgames", "75m: 2-3 theoretical endings from De la Villa's '100 Endgames'. Spar positions against Stockfish Level 6."),
        ("Thursday", "Classical Game Flow", "80m: 1 master game from Chernev or Zurich 1953 studied via ChessBase Replay Training (guess-the-move)."),
        ("Friday", "Tactics & Rapid Play", "85m: 30m Woodpecker speed solving + 1x 15+10 Rapid tournament game (Opening Triad) + human audit."),
        ("Saturday", "Classical Match & Audit", "90-120m: 1 serious classical game (30+20 or 45+15) + engine-free post-mortem + blunder extraction into CBH."),
        ("Sunday", "Active Rest & Culture", "0-30m: Rest day. Watch master broadcasts, read chess history, backup ChessBase databases.")
    ]
    build_table(doc, ["Day", "Focus Area", "Core Activity & Methodology"], weekly_data, [Inches(1.2), Inches(1.8), Inches(3.5)])
    add_diagram(doc, "diag_weekly_schedule.png", "Modular 6-Day Weekly Training Loop")

    doc.add_page_break()

    # ==========================================
    # PART 3: IN-DEPTH COMPARISON & SCENARIOS
    # ==========================================
    doc.add_heading("PART 3: In-Depth Comparison & Scenario Analysis", level=1)
    add_p(doc, "Having defined both curricula in detail, we now evaluate them side-by-side across their core technical dimensions and examine how each functions under two real-world environments: Self-Study and Coaching.")

    doc.add_heading("1. Comprehensive Comparison Matrix", level=2)
    matrix_data = [
        ("Target Rating & Entry Point", "1500-2200+ FIDE. Effective entry barrier is ~1500; at 1350 Elo, requires a mandatory 4-month bridge.", "0-2300+ FIDE. Universal continuum; personal entry point is Stage 3 (1200-1500 Elo)."),
        ("Book Count & Problem Volume", "10 Volumes: 216 instructional chapters, 2,592 deeply annotated test problems.", "8 Curated Texts: ~1,500 targeted puzzles + 100 essential endgames + 150 model games."),
        ("Timeline to 2000+ Elo", "24-36 Months of unyielding linear progression (10-14 hrs/week). Minimal pacing flexibility.", "18-24 Months with agile stage-gating (8-10 hrs/week, high adaptability)."),
        ("Pedagogical Methodology", "Soviet Exam Model: 30m lecture -> 12 written exam problems with strict 10/20 pass gate.", "Modular Spaced-Repetition: Woodpecker reflex automation + De la Villa endgames."),
        ("Calculation & Prophylaxis", "Unmatched, punishing depth down to move 4-6; heavily penalizes missing opponent defenses.", "Layered progression: pattern recognition -> candidate move filters -> Hellsten strategy."),
        ("Endgame Training Model", "Integrated piecemeal: every 4th chapter across 10 books; fragmented progression.", "Systematic progression: Silman's rating hurdles -> De la Villa 100 Endgames."),
        ("Burnout / Dropout Risk", "Extremely High (70-80% dropout for solo learners without structural bridge & discipline).", "Low to Moderate (15-25% dropout); frequent micro-wins and varied study."),
        ("Coaching & Scalability", "Poor for <1500 Elo. Ideal only for dedicated individual 1-on-1 performance coaching.", "Exceptional universality. Can be deployed seamlessly for any student from 0 to 2300+ Elo.")
    ]
    build_table(doc, ["Evaluation Dimension", "Curriculum A: 10-Book Yusupov", "Curriculum B: 6-Stage Modular"], matrix_data, [Inches(1.8), Inches(2.35), Inches(2.35)])
    add_diagram(doc, "diag_comparison_flow.png", "Architectural Flow Comparison: Soviet Exam vs. Modular Loop")

    doc.add_heading("2. Scenario 1: The Self-Study Perspective (Adult Solo Improver at 1350 Elo)", level=2)
    add_p(doc, "Evaluating both paths through the lens of an independent adult student studying without a coach, specifically addressing the user's strong inclination toward the complete 10-book Artur Yusupov syllabus:")

    add_callout(doc, "THE 10-BOOK YUSUPOV PATH: THE SOLO IMPROVER'S GOLDEN CRUCIBLE", [
        ("Why the User's Inclination is Justified", "Artur Yusupov's 10 books construct an unshakeable, grandmaster-grade foundation. Unlike online puzzle websites that reward superficial tactical guessing, Yusupov forces the player to calculate full lines and opponent defenses. If an adult improver finishes all 10 books, reaching 2000-2100+ Elo is practically inevitable."),
        ("The Zero Blind-Spots Advantage", "Solo learners often wonder 'What should I study today?' Yusupov completely removes this cognitive burden: everything—tactics, strategy, positional nuances, endgames—is integrated in an exact, linear master syllabus."),
        ("The Lethal Solo Friction Point (1350 Elo)", "Yusupov Tier 1 (Orange Series) is labeled 'Fundamentals', but its actual difficulty aligns with 1500-1700 FIDE. A 1350 Elo student jumping in raw will score 4/20 or 6/20 on early chapter tests, triggering extreme demoralization and leading to the typical 75% solo dropout rate."),
        ("The Self-Study Survival Playbook", "To successfully conquer the full 10 books alone, the learner MUST implement: (1) The 4-Month Bridge (Giannatos + Chernev + Silman) to reach 1550 Elo before touching Orange Book 1; (2) The 80/20 physical board rule; (3) Absolute intellectual honesty on the 7-day quarantine rule in 'Yusupov_Retests.cbh'; and (4) Pacing of 1 chapter per 1.5 to 2 weeks rather than rushing."),
        ("The Modular Alternative for Solo Study", "Curriculum B offers faster tactical gratification through Woodpecker cycles and lower psychological stress, making it an easier casual self-study path. However, it requires self-discipline to juggle multiple separate books without skipping hard sections."),
        ("Solo Study Verdict", "The Complete 10-Book Yusupov Marathon is fully endorsed and validated as the ultimate self-study curriculum, provided the 4-Month Bridge is completed first to build the necessary tactical armor.")
    ], hex_bg="F0FDF4", hex_border="CBD5E1")

    doc.add_heading("3. Scenario 2: The Coach Perspective (1-on-1 Performance Coach vs Academy Director)", level=2)
    add_p(doc, "Contrasting how real-world professional chess coaches evaluate and deploy these two curricula:")

    add_callout(doc, "COACH EVALUATION 1: THE TRADITIONAL SOVIET / 1-ON-1 PERFORMANCE COACH", [
        ("Coach Profile", "Grandmaster or International Master working privately 1-on-1 with a high-ambition student targeting 2000-2200+ FIDE and master titles."),
        ("Vehement Champion of", "Curriculum A (The Complete 10-Book Yusupov Marathon)."),
        ("Diagnostic Precision", "Yusupov provides ready-made, unvarnished diagnostic data. The coach does not need to invent tests; Yusupov's 20-point rubric instantly identifies calculation laziness, premature resignation, or defensive blindness."),
        ("Elimination of Hand-Waving", "The student cannot bluster their way through lessons: candidate lines and refutations are written in ink. The coach uses the weekly failed test positions as the exact agenda for 1-on-1 coaching sessions."),
        ("Prerequisite Demand", "Demands a disciplined student with 10-14+ hours of weekly capacity and high psychological resilience.")
    ], hex_bg="F8FAFC", hex_border="CBD5E1")

    add_callout(doc, "COACH EVALUATION 2: THE MODERN ACADEMY / MULTI-LEVEL GROUP DIRECTOR", [
        ("Coach Profile", "Director of a modern chess academy or group coaching program training diverse cohorts (ratings spanning 600 to 2200+ Elo)."),
        ("Resounding Champion of", "Curriculum B (The Modern 6-Stage Modular Ladder)."),
        ("Universal Student Scalability", "Yusupov is unteachable in a mixed group: a 1000-rated student will drown, while a 1700-rated student is bored. The Modular Ladder allows coaches to place every student in their exact rating band (Stage 1 to 6) without friction."),
        ("Retention & Zero Dropout", "Frequent micro-victories in Woodpecker and modular endgame drills prevent student discouragement. Academy dropout rates drop from ~70% down to under 20%."),
        ("Curriculum Portability", "Coaches can easily assign modular homework (e.g. 50 Woodpecker puzzles or 3 De la Villa endings) that parents and students can track without complex diagnostic grading.")
    ], hex_bg="FEF3C7", hex_border="CBD5E1")

    doc.add_page_break()

    # ==========================================
    # PART 4: EXECUTION BLUEPRINT FOR YUSUPOV
    # ==========================================
    doc.add_heading("PART 4: Execution Blueprint for the 10-Book Yusupov Marathon", level=1)
    add_p(doc, "Affirming the user's primary inclination: Here is the comprehensive, battle-tested execution blueprint to conquer all 10 Artur Yusupov volumes over 24 months, starting from 1350 Elo and advancing to 2100+ Elo:")

    doc.add_heading("1. Phase-by-Phase 24-Month Master Timeline", level=2)
    add_bullet(doc, "Months 1-4: The Tactical & Strategic Bridge (1350 -> 1550+ Elo)", "Complete Giannatos Ch 1-23, Chernev Games 1-33 (Replay Training in ChessBase), Silman Endgames Class E & D, and lock the Opening Triad. Diagnostic Gate: Clear Build Up 1 Ch 1 with score >= 10/20 and resolve 'My_Missed_Tactics.cbh' with >= 90% accuracy.")
    add_bullet(doc, "Months 5-12: Tier 1 Fundamentals (Orange Series | 1650-1950 Online / 1600-1700 FIDE)", "Execute all 4 volumes: Build Up 1 (24 ch) -> Boost 1 (24 ch) -> Evolution 1 (24 ch) -> Revision & Exam 1 (24 ch). Pace: 3 chapters per month under strict laboratory examination rules. Total: 96 chapters, 1,152 exercises.")
    add_bullet(doc, "Months 13-18: Tier 2 Beyond the Basics (Blue Series | 2050-2150 Online / 1850-1950 FIDE)", "Execute 3 volumes: Build Up 2 (24 ch) -> Boost 2 (24 ch) -> Evolution 2 (24 ch), supplemented by Jeremy Silman's 'How to Reassess Your Chess'. Pace: 4 chapters per month. Total: 72 chapters, 864 exercises.")
    add_bullet(doc, "Months 19-24+: Tier 3 Mastery (Green Series | 2250-2400+ Online / 2100-2200+ FIDE)", "Execute 3 volumes: Build Up 3 (24 ch) -> Boost 3 (24 ch) -> Evolution 3 (24 ch). Total: 72 chapters, 864 exercises. Transition from online Rapid to classical FIDE OTB weekend tournaments.")

    doc.add_heading("2. The Four Cardinal Rules of Yusupov Solo Mastery", level=2)
    add_bullet(doc, "Rule 1: Physical Board & Written Lines Only", "Never attempt Yusupov exercises from a 2D screen or by casual visual inspection. Candidate moves and opponent defensive refutations must be recorded in ink before any piece is moved.")
    add_bullet(doc, "Rule 2: Absolute Quarantine Retest Honesty", "Scores below 10/20 must be logged into 'Yusupov_Retests.cbh' and locked for exactly 7 days. Never re-solve a failed chapter immediately after checking answers.")
    add_bullet(doc, "Rule 3: Enforce the 80/20 Training Split", "80% of weekly training time must be spent in active physical board calculation and 15+10 Rapid play; exactly 20% in post-mortem review and blunder logging.")
    add_bullet(doc, "Rule 4: Maintain the Opening Triad Freeze", "Do not deviate into novel opening sidelines. Keep the Queen's Gambit, Caro-Kann, and Slav trees locked at 6-8 moves until Tier 2 is cleared.")

    add_diagram(doc, "diag_decision_tree.png", "Decision Matrix Validating the 10-Book Yusupov Curriculum Commitment")

    doc.add_heading("3. Immediate 30-Day Launch Action Items (Day 1 to 30 Checklist)", level=2)
    add_bullet(doc, "Day 1-3: Hardware & Environment Setup", "Set up Staunton #5/#6 wooden tournament board on desk. Initialize ChessBase 5-database suite ('My_Games.cbh', 'Repertoire_White.cbh', 'Repertoire_Black.cbh', 'My_Missed_Tactics.cbh', 'Yusupov_Retests.cbh').")
    add_bullet(doc, "Day 4-7: Opening Triad Minimum Viable Trees", "Input and save 6-8 move core skeleton trees in ChessBase: (1) Queen's Gambit (1.d4 d5 2.c4), (2) Caro-Kann (1.e4 c6 2.d4 d5), (3) Slav Defense (1.d4 d5 2.c4 c6). Freeze opening study.")
    add_bullet(doc, "Day 8-20: Bridge Phase Tactical Ignition", "Solve Chapters 1-8 of Peter Giannatos's 'Everyone's First Chess Workbook' on the physical board. Write all solution variations down.")
    add_bullet(doc, "Day 21-30: Bridge Phase Game Flow & Classical Play", "Replay Games 1-6 of Chernev's 'Logical Chess' via ChessBase Replay Training. Play 1x 15+10 Rapid tournament game every other day (Opening Triad only); conduct immediate human post-mortems and harvest all blunders into 'My_Missed_Tactics.cbh'.")

    # Save document
    doc.save(DOCX_OUT)
    print(f"Successfully generated full Word document at {DOCX_OUT}")

if __name__ == "__main__":
    generate_full_document()
