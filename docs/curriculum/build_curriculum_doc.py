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

def generate_yusupov_solo_document():
    doc = docx.Document()
    
    # Page setup
    for sec in doc.sections:
        sec.top_margin = Inches(1.0)
        sec.bottom_margin = Inches(1.0)
        sec.left_margin = Inches(1.0)
        sec.right_margin = Inches(1.0)
        sec.page_width = Inches(8.5)
        sec.page_height = Inches(11.0)
        
        hp = sec.header.paragraphs[0]
        hp.text = "Solo Adult Chess Mastery | Complete 10-Book Artur Yusupov Training System"
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.runs[0]
        hrun.font.name = "Consolas"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
        
        fp = sec.footer.paragraphs[0]
        fp.text = "Consolas Monospace Edition  |  Solo Self-Study Blueprint  |  1350 to 2100+ Elo"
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
    r_title = p_title.add_run("The Solo Adult Improver's Master Blueprint: The Complete 10-Book Artur Yusupov Training System")
    r_title.font.name = "Consolas"
    r_title.font.size = Pt(17)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    
    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(10)
    r_sub = p_sub.add_run("Comprehensive Self-Study Implementation Manual: From 1350 Elo Base to 2100+ Master Horizon")
    r_sub.font.name = "Consolas"
    r_sub.font.size = Pt(11)
    r_sub.font.bold = True
    r_sub.font.color.rgb = RGBColor(0x0F, 0x4C, 0x81)
    
    add_callout(doc, "OPERATIONAL SPECIFICATIONS & STUDY PARAMETERS", [
        ("Core System", "Artur Yusupov Complete 10-Volume Training Course (Quality Chess)."),
        ("Learner Profile", "Solo adult self-studying player starting at ~1350 Elo without a coach."),
        ("Target Horizon", "2100+ Elo / Classical FIDE Candidate Master strength over 24 months."),
        ("Core Methodology", "Soviet written diagnostic exams, physical board calculation, 80/20 active split."),
        ("Critical De-Risking", "Mandatory Phase 1 Bridge (Months 1-4) to prevent premature burnout and test failure."),
    ], hex_bg="F8FAFC", hex_border="CBD5E1")

    # ==========================================
    # PART 1: ACTIVE-LEARNING INFRASTRUCTURE
    # ==========================================
    doc.add_heading("PART 1: Technical Infrastructure & Active-Learning Environment", level=1)
    add_p(doc, "To succeed in self-study without external coaching, the adult improver must build an uncompromising physical and digital environment that eliminates superficial guessing and screen habits:")

    doc.add_heading("1. Strict Physical Tournament Board Discipline", level=2)
    add_bullet(doc, "Staunton Wooden Board (#5 or #6)", "All tactical problem solving, chapter lecture replays, and calculation drills must occur on a full-sized wooden board on your desk. Never calculate Yusupov exercises directly from a 2D screen or by casually glancing at diagrams.")
    add_bullet(doc, "Strict No-Touch Calculation Rule", "Under no circumstances may pieces be touched while analyzing candidate moves. Every candidate line must be calculated to conclusion entirely in the mind and committed to a paper notebook before any piece is physically moved.")
    add_bullet(doc, "Classical OTB Stamina", "Physical board training builds genuine visualization stamina, completely eradicating the amateur habit of 'clicking around to see if it works.'")

    doc.add_heading("2. ChessBase 5-Database Suite", level=2)
    add_p(doc, "All personal training data is partitioned into five dedicated ChessBase databases:")
    add_bullet(doc, "My_Games.cbh", "Logs all personal 15+10 Rapid and classical tournament games. Every game receives an immediate engine-free human post-mortem before computer analysis.")
    add_bullet(doc, "Repertoire_White.cbh", "Houses the frozen Queen's Gambit opening tree (6-8 moves deep).")
    add_bullet(doc, "Repertoire_Black.cbh", "Houses the locked Caro-Kann (vs 1.e4) and Slav Defense (vs 1.d4) opening trees.")
    add_bullet(doc, "My_Missed_Tactics.cbh", "Harvests every tactical blunder committed in your own games for automated spaced-repetition re-solving.")
    add_bullet(doc, "Yusupov_Retests.cbh", "Quarantines every Yusupov chapter test where score fell below 10/20 points for mandatory 7-day lockout re-testing.")

    doc.add_heading("3. The Classical Opening Triad (6-8 Move MVTs)", level=2)
    add_p(doc, "Opening theory is strictly frozen at 6-8 move minimum viable trees (MVTs) to eliminate opening-theory rabbit holes:")
    add_bullet(doc, "White: Queen's Gambit (1.d4 d5 2.c4)", "Establishes classical space control, central tension, and master-level positional education.")
    add_bullet(doc, "Black vs 1.e4: Caro-Kann Defense (1.e4 c6 2.d4 d5)", "Builds a rock-solid pawn structure, predictable pawn breaks (...c5, ...e5), and resilient endgame defense.")
    add_bullet(doc, "Black vs 1.d4/1.c4/1.Nf3: Slav Defense (1.d4 d5 2.c4 c6)", "Harmonizes seamlessly with the Caro-Kann pawn spine, eliminating opening confusion while securing active piece play.")

    add_diagram(doc, "diag_baseline.png", "Active-Learning Technical Foundation (Board, Databases & Opening Triad)")

    doc.add_page_break()

    # ==========================================
    # PART 2: THE 4-MONTH PREPARATORY BRIDGE
    # ==========================================
    doc.add_heading("PART 2: Phase 1 — The Mandatory 4-Month Bridge (1350 -> 1550+ Elo)", level=1)
    add_p(doc, "The #1 cause of failure in self-studying Yusupov is premature entry. Artur Yusupov labeled his Orange Series 'Fundamentals', but its actual diagnostic entry barrier is ~1500 FIDE. A 1350 Elo learner who starts Yusupov Orange directly will score 4/20 or 6/20 on early tests, leading to severe demoralization and quitting within 3 weeks.")
    add_p(doc, "Phase 1 constructs the prerequisite tactical vocabulary, game flow, and endgame foundation over 4 structured months:")

    doc.add_heading("1. Month-by-Month Bridge Curriculum", level=2)
    add_bullet(doc, "Month 1: Foundational Tactical Motifs & Repertoire Lock", "Core Text: Peter Giannatos, 'Everyone's First Chess Workbook' (Chapters 1-8). Focus: Pins, forks, double attacks, skewers. Action: Input and freeze Queen's Gambit, Caro-Kann, and Slav 6-8 move trees in ChessBase.")
    add_bullet(doc, "Month 2: Game Flow, Classical Attacks & Basic Endgames", "Texts: Giannatos (Chapters 9-16: discovered attacks, removing the guard, deflection) + Irving Chernev, 'Logical Chess: Move by Move' (Games 1-12 via ChessBase Replay Training, guess-the-move) + Jeremy Silman, 'Complete Endgame Course' (Part 2: Class E).")
    add_bullet(doc, "Month 3: Dynamic Calculation & Intermediate Endgames", "Texts: Giannatos (Chapters 17-23: clearance sacrifices, pawn promotion breakthroughs) + Chernev (Games 13-25) + Silman (Part 3: Class D: King & Pawn opposition, key squares).")
    add_bullet(doc, "Month 4: Consolidation & The Diagnostic Gate", "Texts: Chernev (Games 26-33) + Woodpecker re-solve of all positions in 'My_Missed_Tactics.cbh' (target: >= 90% accuracy).")

    doc.add_heading("2. The Phase 1 Diagnostic Gate (Readiness Verification)", level=2)
    add_p(doc, "Before purchasing or opening Yusupov Orange Book 1, the player must pass this strict gate:")
    add_bullet(doc, "Gate Test", "Set up Chapter 1 of 'Build Up Your Chess 1' on the physical board under strict 60-minute exam conditions.")
    add_bullet(doc, "Passing Score", "Score >= 10/20 points using strict Soviet grading (0 credit if opponent defense missed).")
    add_bullet(doc, "Outcome", "If passed: Unlocks Phase 2 (Tier 1 Orange). If failed: Spend 2 additional weeks re-solving Giannatos Chapters 10-23 and re-test on Chapter 2.")

    add_callout(doc, "WHY ADULT IMPROVERS SUCCEED WITH THE BRIDGE", [
        ("Confidence Armor", "Entering Yusupov with 1550+ calculation strength transforms Yusupov tests from humiliating failure into an exhilarating intellectual challenge."),
        ("Physical Routine Established", "By Month 4, the habit of sitting at the wooden board with a notebook and clock is automatic, removing resistance."),
        ("Zero Guessing", "Chernev teaches the 'why' behind master moves; Giannatos ingrains the tactical triggers; Silman ensures endgames are never lost by accident.")
    ], hex_bg="F0FDF4", hex_border="CBD5E1")

    doc.add_page_break()

    # ==========================================
    # PART 3: THE 10-BOOK SYLLABUS ARCHITECTURE
    # ==========================================
    doc.add_heading("PART 3: The Complete 10-Book Syllabus Architecture (24-Month Roadmap)", level=1)
    add_p(doc, "Artur Yusupov's award-winning course spans 10 volumes, 216 instructional chapters, and 2,592 deeply annotated test problems divided into three progressive tiers:")

    doc.add_heading("1. Tier 1: Fundamentals — The Orange Series (Months 5–12)", level=2)
    add_p(doc, "Target Rating: 1650-1950 Online / 1600-1700 FIDE. Four volumes executed chronologically:")
    add_bullet(doc, "Book 1: Build Up Your Chess 1 — The Fundamentals", "24 chapters, 288 exercises. Focus: Basic mating motifs, double attacks, opening principles, simple pawn endgames.")
    add_bullet(doc, "Book 2: Boost Your Chess 1 — The Fundamentals", "24 chapters, 288 exercises. Focus: King activity, outposts, weak pawns, knight vs bishop endgames, back-rank weaknesses.")
    add_bullet(doc, "Book 3: Chess Evolution 1 — The Fundamentals", "24 chapters, 288 exercises. Focus: Combining tactical motifs, open files, lead in development, rook endings.")
    add_bullet(doc, "Book 4: Revision & Exam 1 — The Fundamentals", "24 chapters, 288 comprehensive diagnostic exercises. Focus: Final exam consolidating all Tier 1 concepts; reveals remaining defects.")
    add_bullet(doc, "Tier 1 Total", "96 instructional chapters, 1,152 test positions solved on the wooden board. Pacing: ~3 chapters per month.")

    doc.add_heading("2. Tier 2: Beyond the Basics — The Blue Series (Months 13–18)", level=2)
    add_p(doc, "Target Rating: 2050-2150 Online / 1850-1950 FIDE. Three volumes supplemented by positional strategy:")
    add_bullet(doc, "Book 5: Build Up Your Chess 2 — Beyond the Basics", "24 chapters, 288 exercises. Focus: Multi-move combinations, good and bad bishops, rook and pawn endings.")
    add_bullet(doc, "Book 6: Boost Your Chess 2 — Beyond the Basics", "24 chapters, 288 exercises. Focus: The initiative, pawn structures, exchange sacrifices, dynamic defense.")
    add_bullet(doc, "Book 7: Chess Evolution 2 — Beyond the Basics", "24 chapters, 288 exercises. Focus: Prophylactic thinking, weak complexes, complex minor piece endings.")
    add_bullet(doc, "Positional Supplement", "Study Jeremy Silman's 'How to Reassess Your Chess (4th Ed)' in parallel to master imbalance evaluation.")
    add_bullet(doc, "Tier 2 Total", "72 chapters, 864 test positions. Pacing: ~4 chapters per month.")

    doc.add_heading("3. Tier 3: Mastery — The Green Series (Months 19–24+)", level=2)
    add_p(doc, "Target Rating: 2250-2400+ Online / 2100-2200+ FIDE. Three master-level volumes:")
    add_bullet(doc, "Book 8: Build Up Your Chess 3 — Mastery", "24 chapters, 288 exercises. Focus: Deep calculation trees, pawn play in the endgame, quiet candidate moves.")
    add_bullet(doc, "Book 9: Boost Your Chess 3 — Mastery", "24 chapters, 288 exercises. Focus: Master prophylaxis ('what does opponent want?'), dynamic counter-play, bishop pairs.")
    add_bullet(doc, "Book 10: Chess Evolution 3 — Mastery", "24 chapters, 288 exercises. Focus: Grandmaster conversion technique, complex theoretical endgames, psychological toughness.")
    add_bullet(doc, "Competitive Transition", "Transition from online Rapid games to serious classical FIDE OTB weekend tournaments.")

    add_diagram(doc, "diag_yusupov_phases.png", "The 24-Month 10-Book Master Roadmap (Bridge -> Orange -> Blue -> Green)")

    doc.add_page_break()

    # ==========================================
    # PART 4: THE CHAPTER PROTOCOL & QUARANTINE
    # ==========================================
    doc.add_heading("PART 4: The 4-Step Chapter Examination Protocol & Quarantine System", level=1)
    add_p(doc, "Every single chapter across all 10 volumes must be executed under rigorous laboratory conditions. Adhering to this protocol is what separates successful masters from players who quit:")

    doc.add_heading("1. The 4-Step Examination Protocol", level=2)
    add_bullet(doc, "Step 1: 30-Minute Physical Board Lecture", "Set up every diagram on the Staunton wooden board. Manually play through master games and sample variations. Never scan moves casually from the printed page.")
    add_bullet(doc, "Step 2: 60-Minute 12-Problem Written Examination", "Set a 60-minute countdown timer. Hands off pieces! Write complete candidate variations, critical key moves, and the opponent's best defensive refutations down in a physical notebook.")
    add_bullet(doc, "Step 3: Strict Soviet Grading Matrix", "Compare your written solutions against Yusupov's point rubric. Total score is out of 20 points. Cardinal Rule: Award ZERO points if the opponent's best defensive reply was missed, regardless of whether your first move was correct.")
    add_bullet(doc, "Step 4: The 7-Day Quarantine Retest Rule", "Score >= 10/20 points: Chapter passed; advance to next chapter. Score < 10/20 points: FAILED. Quarantined in 'Yusupov_Retests.cbh' for exactly 7 days. Retest requires >= 16/20 to clear.")

    add_diagram(doc, "diag_chapter_protocol.png", "The Standardized 4-Step Chapter Protocol & 7-Day Quarantine Loop")

    doc.add_heading("2. The Psychological Guard: Eliminating Self-Delusion", level=2)
    add_p(doc, "Solo adult improvers routinely fall into the trap of looking at the solution and thinking 'I saw that move!' or 'I would have played that in a real game.'")
    add_bullet(doc, "Ink is the Truth", "If a move or opponent defensive reply is not written in ink in your notebook, it does not exist. Period.")
    add_bullet(doc, "Embrace Low Scores as Diagnostics", "Scoring 8/20 is not a failure; it is objective medical proof of a calculation blind spot. It tells you exactly what to fix.")
    add_bullet(doc, "The 7-Day Quarantine Lockout", "Never re-test a failed chapter on the same day or the next day. Short-term visual memory will trick you into thinking you understand it. Only after 7 days does genuine conceptual calculation get tested.")

    doc.add_page_break()

    # ==========================================
    # PART 5: DAILY & WEEKLY TRAINING BLUEPRINT
    # ==========================================
    doc.add_heading("PART 5: Daily & Weekly Training Blueprint for Busy Adults", level=1)
    add_p(doc, "Self-study success depends on consistency rather than sporadic marathon sessions. The daily 75-90 minute routine is built around the enforced 80/20 training rule:")

    doc.add_heading("1. The Daily 75–90 Minute Active Circuit", level=2)
    add_bullet(doc, "Block 1: Warmup & Pattern Ignition (10 Min)", "Solve 5-10 familiar speed tactical motifs in ChessBase or from 'My_Missed_Tactics.cbh' on screen. Purpose: Awaken visual cortex and prime pattern recognition without calculation strain.")
    add_bullet(doc, "Block 2: Deep Effortful Calculation (45-50 Min)", "Yusupov chapter master lecture or 6-12 test problems on the physical Staunton board. Strict hands-off discipline; all variations written down in notebook.")
    add_bullet(doc, "Block 3: Practical Play & Human Post-Mortem (25-30 Min)", "One 15+10 Rapid tournament game (Opening Triad only). Conduct an immediate engine-free human post-mortem in 'My_Games.cbh', followed by Stockfish blunder extraction into 'My_Missed_Tactics.cbh'.")

    doc.add_heading("2. The Enforced 80/20 Training Split", level=2)
    add_bullet(doc, "80% Active Effort", "Allocated strictly to effortful wooden-board calculation and serious 15+10 tournament play.")
    add_bullet(doc, "20% Review & Logging", "Allocated to engine-free post-mortem review and blunder database curation. Zero passive reading or opening video watching.")

    add_diagram(doc, "diag_daily_session.png", "Daily 75-90 Minute Active Training Circuit")

    doc.add_heading("3. Weekly Schedule for Working Adults", level=2)
    sched_data = [
        ("Monday", "Yusupov Chapter Lecture", "30m board lecture setup + first 6 test problems written in notebook."),
        ("Tuesday", "Yusupov Chapter Exam", "Complete remaining 6 test problems under 30m timer + strict grading."),
        ("Wednesday", "Play & Error Review", "1x 15+10 Rapid game (Opening Triad) + deep human post-mortem in CBH."),
        ("Thursday", "Retests & Tactics", "Quarantine retests from 'Yusupov_Retests.cbh' + 30m speed solving."),
        ("Friday", "New Yusupov Chapter", "Next chapter lecture replay on wooden board + notebook notation."),
        ("Saturday", "Classical Game / Exam", "60-min complete 12-problem exam or 1 serious 30+20 classical match."),
        ("Sunday", "Active Rest & Backup", "0-30m: Rest day. Watch master broadcasts, backup ChessBase databases.")
    ]
    build_table(doc, ["Day", "Focus Area", "Core Activity & Methodology"], sched_data, [Inches(1.2), Inches(2.0), Inches(3.3)])

    doc.add_heading("4. The 30-Minute Maintenance Protocol for Busy Days", level=2)
    add_p(doc, "When professional or personal obligations make 75-90 minutes impossible, never skip the day entirely. Execute this 30-minute maintenance routine:")
    add_bullet(doc, "10 Min", "Solve 5 speed tactical puzzles from 'My_Missed_Tactics.cbh'.")
    add_bullet(doc, "20 Min", "Solve exactly 2-3 Yusupov exam problems on the physical board with written candidate variations.")

    doc.add_page_break()

    # ==========================================
    # PART 6: BURNOUT PREVENTION & TROUBLESHOOTING
    # ==========================================
    doc.add_heading("PART 6: Solo Adult Burnout Prevention & Troubleshooting Playbook", level=1)
    add_p(doc, "Adult improvers face unique challenges: cognitive fatigue after work, busy schedules, and fragile chess egos. Here is how to diagnose and overcome the 4 fatal traps:")

    doc.add_heading("1. The Four Fatal Traps & Antidotes", level=2)
    add_bullet(doc, "Trap 1: The 'Orange Shock' (Early Demoralization)", "Cause: Starting Yusupov Orange at 1350 Elo and scoring 4/20. Antidote: Stop immediately. Complete the Phase 1 Bridge (Giannatos + Chernev + Silman) to build 1550+ armor before resuming.")
    add_bullet(doc, "Trap 2: The 'Rush Trap' (Pacing Overload)", "Cause: Trying to finish 1 book per month. 24 chapters x 12 complex problems = 288 master positions. Rushing destroys retention. Antidote: Adopt a sustainable pace of 1 chapter per 1.5 to 2 weeks. Finishing all 10 books in 24 months is a world-class achievement.")
    add_bullet(doc, "Trap 3: The 'Screen Trap' (Passive Skimming)", "Cause: Reading Yusupov on Kindle or tablet without setting up pieces. Yields zero visualization muscle. Antidote: Board and notebook only. If the board is not set up, do not study.")
    add_bullet(doc, "Trap 4: The 'Engine Trap' (Instant Feedback Addiction)", "Cause: Checking Stockfish immediately after playing or solving. Destroys independent analytical confidence. Antidote: Total engine ban. Identify errors with your own brain during human post-mortem first; turn on Stockfish only for the final 5 minutes to catch tactical oversights.")

    doc.add_heading("2. Managing Cognitive Fatigue After Work", level=2)
    add_bullet(doc, "Morning Deep Work", "If possible, execute Block 2 (Yusupov calculation) in the morning for 45 minutes before work when your brain is sharp.")
    add_bullet(doc, "Evening Low-Friction Play", "Save Block 3 (15+10 Rapid game and post-mortem) for the evening.")
    add_bullet(doc, "Mental Freshness Rule", "Never attempt a Yusupov 12-problem exam when exhausted. Swap with game replay or missed tactics if cognitive energy is depleted.")

    doc.add_page_break()

    # ==========================================
    # PART 7: EXECUTION BLUEPRINT & 30-DAY LAUNCH
    # ==========================================
    doc.add_heading("PART 7: The Four Cardinal Rules & Immediate 30-Day Launch Checklist", level=1)
    add_p(doc, "Commit these non-negotiable principles to memory before opening your first chess book:")

    doc.add_heading("1. The Four Cardinal Rules of Yusupov Mastery", level=2)
    add_bullet(doc, "Rule 1: Physical Board & Written Lines Only", "Candidate variations, candidate moves, and opponent defensive refutations must be recorded in ink before touching pieces.")
    add_bullet(doc, "Rule 2: Absolute 7-Day Quarantine Retest Honesty", "Scores below 10/20 must be logged into 'Yusupov_Retests.cbh' and locked for exactly 7 days. Never re-solve immediately after checking answers.")
    add_bullet(doc, "Rule 3: Enforce the 80/20 Training Split", "80% of weekly training time spent in active physical board calculation & Rapid play; exactly 20% in post-mortem review and blunder logging.")
    add_bullet(doc, "Rule 4: Maintain the Opening Triad Freeze", "Do not deviate into novel opening sidelines. Keep Queen's Gambit, Caro-Kann, and Slav trees locked at 6-8 moves until Tier 2 is cleared.")

    doc.add_heading("2. Immediate 30-Day Launch Action Items (Day 1 to 30 Checklist)", level=2)
    add_bullet(doc, "Days 1-3: Hardware & Environment Setup", "Set up Staunton #5/#6 wooden tournament board on desk. Initialize ChessBase 5-database suite ('My_Games.cbh', 'Repertoire_White.cbh', 'Repertoire_Black.cbh', 'My_Missed_Tactics.cbh', 'Yusupov_Retests.cbh'). Purchase physical notebook and timer.")
    add_bullet(doc, "Days 4-7: Opening Triad Minimum Viable Trees", "Input and save 6-8 move core skeleton trees in ChessBase: (1) Queen's Gambit (1.d4 d5 2.c4), (2) Caro-Kann (1.e4 c6 2.d4 d5), (3) Slav Defense (1.d4 d5 2.c4 c6). Freeze opening study completely.")
    add_bullet(doc, "Days 8-20: Bridge Phase Tactical Ignition", "Solve Chapters 1-8 of Peter Giannatos's 'Everyone's First Chess Workbook' on the physical board. Write all solution variations down.")
    add_bullet(doc, "Days 21-30: Bridge Phase Game Flow & Classical Play", "Replay Games 1-6 of Chernev's 'Logical Chess' via ChessBase Replay Training. Play 1x 15+10 Rapid tournament game every other day (Opening Triad only); conduct immediate human post-mortems and harvest all blunders into 'My_Missed_Tactics.cbh'.")

    # Save
    doc.save(DOCX_OUT)
    print(f"Successfully generated solo adult Yusupov master document at {DOCX_OUT}")

if __name__ == "__main__":
    generate_yusupov_solo_document()
