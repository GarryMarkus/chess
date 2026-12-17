import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

DOCX_OUT = r"docs\curriculum\Chess_Curriculum_Comparison.docx"
DIAG_DIR = r"docs\curriculum\diagrams"

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=65, bottom=65, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = parse_xml(f'<w:{m} {nsdecls("w")} w:w="{val}" w:type="dxa"/>')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_borders(cell, top=None, bottom=None, left=None, right=None, sz="4", color="CBD5E1"):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = OxmlElement('w:tcBorders')
    borders = {'top': top, 'bottom': bottom, 'left': left, 'right': right}
    for border_name, border_color in borders.items():
        if border_color is not None:
            node = parse_xml(f'<w:{border_name} {nsdecls("w")} w:val="single" w:sz="{sz}" w:space="0" w:color="{border_color}"/>')
            tcBorders.append(node)
        else:
            node = parse_xml(f'<w:{border_name} {nsdecls("w")} w:val="none"/>')
            tcBorders.append(node)
    tcPr.append(tcBorders)

def set_row_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

def set_row_header(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))

def add_p(doc, text, bold_prefix=None, space_before=0, space_after=4, keep_with_next=False):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    if keep_with_next:
        p.paragraph_format.keep_with_next = True
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Consolas"
        r_pre.font.size = Pt(10)
        r_pre.font.bold = True
        r_pre.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    r = p.add_run(text)
    r.font.name = "Consolas"
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)
    return p

def add_bullet(doc, lead, text, space_before=1, space_after=3):
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.left_indent = Inches(0.25)
    
    rb = p.add_run("• ")
    rb.font.name = "Consolas"
    rb.font.size = Pt(10)
    rb.font.bold = True
    rb.font.color.rgb = RGBColor(0x0F, 0x4C, 0x81)
    
    if lead:
        rl = p.add_run(lead + ": ")
        rl.font.name = "Consolas"
        rl.font.size = Pt(10)
        rl.font.bold = True
        rl.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
        
    rt = p.add_run(text)
    rt.font.name = "Consolas"
    rt.font.size = Pt(10)
    rt.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    return p

def add_callout(doc, title, bullets=None, text_paragraphs=None, hex_bg="F8FAFC", hex_border="0F4C81", title_color=(0x0F, 0x4C, 0x81)):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    
    set_row_cant_split(tbl.rows[0])
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.80)
    set_cell_background(cell, hex_bg)
    set_cell_margins(cell, top=100, bottom=100, left=150, right=150)
    set_cell_borders(cell, top=hex_border, bottom=hex_border, left=hex_border, right=hex_border, sz="6")
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(title)
    run.font.name = "Consolas"
    run.font.size = Pt(10)
    run.font.bold = True
    run.font.color.rgb = RGBColor(*title_color)
    
    if text_paragraphs:
        for tp in text_paragraphs:
            p_tp = cell.add_paragraph()
            p_tp.paragraph_format.space_before = Pt(2)
            p_tp.paragraph_format.space_after = Pt(3)
            p_tp.paragraph_format.line_spacing = 1.15
            r = p_tp.add_run(tp)
            r.font.name = "Consolas"
            r.font.size = Pt(9.5)
            r.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    if bullets:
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
            r_bullet.font.color.rgb = RGBColor(*title_color)
            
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
    return tbl

def add_diagram(doc, filename, figure_num, caption_text, width_in=6.0, page_break_before=False):
    path = os.path.join(DIAG_DIR, filename)
    if not os.path.exists(path):
        raise FileNotFoundError(f"Diagram file not found: {path}")
    p = doc.add_paragraph()
    if page_break_before:
        p.paragraph_format.page_break_before = True
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run()
    run.add_picture(path, width=Inches(width_in))
    
    cp = doc.add_paragraph(style='Caption')
    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cp.paragraph_format.space_before = Pt(2)
    cp.paragraph_format.space_after = Pt(8)
    crun_fig = cp.add_run(f"Figure {figure_num}: ")
    crun_fig.font.name = "Consolas"
    crun_fig.font.size = Pt(9.0)
    crun_fig.font.bold = True
    crun_fig.font.color.rgb = RGBColor(0x0F, 0x4C, 0x81)
    
    crun = cp.add_run(caption_text)
    crun.font.name = "Consolas"
    crun.font.size = Pt(9.0)
    crun.font.italic = True
    crun.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

def build_styled_table(doc, headers, data, col_widths, hdr_bg="1E293B", alt_bg="F8FAFC", border_color="CBD5E1"):
    tbl = doc.add_table(rows=len(data) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    
    # Header Row
    hdr_row = tbl.rows[0]
    set_row_cant_split(hdr_row)
    set_row_header(hdr_row)
    for i, title in enumerate(headers):
        cell = hdr_row.cells[i]
        cell.width = col_widths[i]
        set_cell_background(cell, hdr_bg)
        set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
        set_cell_borders(cell, top=border_color, bottom="0F4C81", left=border_color, right=border_color, sz="4")
        p = cell.paragraphs[0]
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
        row = tbl.rows[row_idx + 1]
        set_row_cant_split(row)
        bg_color = alt_bg if row_idx % 2 == 1 else "FFFFFF"
        for col_idx in range(len(headers)):
            cell = row.cells[col_idx]
            cell.width = col_widths[col_idx]
            set_cell_background(cell, bg_color)
            set_cell_margins(cell, top=65, bottom=65, left=120, right=120)
            set_cell_borders(cell, top=border_color, bottom=border_color, left=border_color, right=border_color, sz="4")
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            val = row_vals[col_idx]
            run = p.add_run(val)
            run.font.name = "Consolas"
            run.font.size = Pt(9.0)
            if col_idx == 0:
                run.font.bold = True
                run.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
            else:
                run.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    return tbl

def build_metadata_strip(doc, items):
    tbl = doc.add_table(rows=1, cols=len(items))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    
    total_w = Inches(6.8)
    col_w = total_w / len(items)
    
    row = tbl.rows[0]
    set_row_cant_split(row)
    for i, (label, val) in enumerate(items):
        cell = row.cells[i]
        cell.width = col_w
        set_cell_background(cell, "F1F5F9")
        set_cell_margins(cell, top=65, bottom=65, left=80, right=80)
        set_cell_borders(cell, top="0F4C81", bottom="CBD5E1", left="CBD5E1", right="CBD5E1", sz="4")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        
        r_lbl = p.add_run(label.upper() + "\n")
        r_lbl.font.name = "Consolas"
        r_lbl.font.size = Pt(8.0)
        r_lbl.font.bold = True
        r_lbl.font.color.rgb = RGBColor(0x0F, 0x4C, 0x81)
        
        r_val = p.add_run(val)
        r_val.font.name = "Consolas"
        r_val.font.size = Pt(9.0)
        r_val.font.bold = True
        r_val.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    return tbl

def generate_curriculum_document():
    doc = docx.Document()
    
    # -------------------------------------------------------------
    # Page setup: Printable 0.85 in margins (width = 8.5 in, height = 11 in)
    # Content width = 8.5 - 2*(0.85) = 6.80 inches
    # -------------------------------------------------------------
    for sec in doc.sections:
        sec.top_margin = Inches(0.85)
        sec.bottom_margin = Inches(0.85)
        sec.left_margin = Inches(0.85)
        sec.right_margin = Inches(0.85)
        sec.page_width = Inches(8.5)
        sec.page_height = Inches(11.0)
        sec.different_first_page_header_footer = True
        
        # Suppressed on Title Page (First Page)
        sec.first_page_header.paragraphs[0].text = ""
        sec.first_page_footer.paragraphs[0].text = ""
        
        # Running Header (Pages 2+)
        hp = sec.header.paragraphs[0]
        hp.text = "The Complete Chess Master Curriculum | 0 to 2100+ Elo Master Track"
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.runs[0]
        hrun.font.name = "Consolas"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
        
        # Running Footer (Pages 2+): Page X of Y
        fp = sec.footer.paragraphs[0]
        fp.text = ""
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_font = '<w:rPr><w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/><w:sz w:val="18"/><w:color w:val="64748B"/></w:rPr>'
        footer_xml = parse_xml(
            f'<w:p {nsdecls("w")}><w:pPr><w:pStyle w:val="Footer"/><w:jc w:val="center"/></w:pPr>'
            f'<w:r>{r_font}<w:t xml:space="preserve">Page </w:t></w:r>'
            f'<w:fldSimple w:instr="PAGE"><w:r>{r_font}<w:t>1</w:t></w:r></w:fldSimple>'
            f'<w:r>{r_font}<w:t xml:space="preserve"> of </w:t></w:r>'
            f'<w:fldSimple w:instr="NUMPAGES"><w:r>{r_font}<w:t>1</w:t></w:r></w:fldSimple>'
            f'</w:p>'
        )
        fp._p.getparent().replace(fp._p, footer_xml)

    # -------------------------------------------------------------
    # Styles definition
    # -------------------------------------------------------------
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
    h1.font.size = Pt(14)
    h1.font.bold = True
    h1.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    h1.paragraph_format.space_before = Pt(14)
    h1.paragraph_format.space_after = Pt(6)
    h1.paragraph_format.keep_with_next = True
    h1.paragraph_format.page_break_before = True
    
    h2 = styles['Heading 2']
    h2.font.name = 'Consolas'
    h2.font.size = Pt(11.5)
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

    # =============================================================
    # TITLE PAGE (PAGE 1)
    # =============================================================
    p_title_pre = doc.add_paragraph()
    p_title_pre.paragraph_format.space_before = Pt(36)
    p_title_pre.paragraph_format.space_after = Pt(0)
    
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(8)
    p_title.paragraph_format.line_spacing = 1.15
    r_title = p_title.add_run("The Complete Chess Master Curriculum: From Absolute Beginner (0 Elo) to Master Horizon (2100+ Elo)")
    r_title.font.name = "Consolas"
    r_title.font.size = Pt(19)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    
    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_before = Pt(4)
    p_sub.paragraph_format.space_after = Pt(20)
    p_sub.paragraph_format.line_spacing = 1.15
    r_sub = p_sub.add_run("Foundational Mechanics, Diagnostic Gateways, and the Complete 10-Book Artur Yusupov Training System")
    r_sub.font.name = "Consolas"
    r_sub.font.size = Pt(11)
    r_sub.font.bold = True
    r_sub.font.color.rgb = RGBColor(0x0F, 0x4C, 0x81)
    
    p_spec_heading = doc.add_paragraph()
    p_spec_heading.paragraph_format.space_before = Pt(12)
    p_spec_heading.paragraph_format.space_after = Pt(6)
    p_spec_heading.paragraph_format.keep_with_next = True
    r_spec_heading = p_spec_heading.add_run("OPERATIONAL SPECIFICATIONS & SYSTEM ARCHITECTURE")
    r_spec_heading.font.name = "Consolas"
    r_spec_heading.font.size = Pt(10.5)
    r_spec_heading.font.bold = True
    r_spec_heading.font.color.rgb = RGBColor(0x0F, 0x4C, 0x81)

    spec_data = [
        ("Complete Continuum", "Spans 0 Elo (Absolute Beginner) to 2100+ Elo (Classical FIDE Candidate Master)."),
        ("Foundational Bedrock", "Modules 1-6 (Board Setup, Piece Dynamics, Special Rules, Terminations, Vision, 1-Move Tactics)."),
        ("Prerequisite Shield", "Phase 1 Developing Bridge (Months 1-4 | Giannatos, Chernev, Silman) to prevent premature test failure."),
        ("Master System", "The complete 10-Volume Artur Yusupov Training Course (Orange, Blue, Green | Quality Chess)."),
        ("Active Environment", "Physical tournament board, strict no-touch calculation, ChessBase 5-DB suite, locked opening triad.")
    ]
    build_styled_table(doc, ["Dimension / Parameter", "Architectural Specification & Methodology"], spec_data, [Inches(2.1), Inches(4.7)])

    # Page break after Title Page
    doc.add_page_break()

    # =============================================================
    # TABLE OF CONTENTS (PAGE 2)
    # =============================================================
    p_toc_title = doc.add_paragraph()
    p_toc_title.paragraph_format.space_before = Pt(0)
    p_toc_title.paragraph_format.space_after = Pt(8)
    p_toc_title.paragraph_format.keep_with_next = True
    r_toc_title = p_toc_title.add_run("Table of Contents")
    r_toc_title.font.name = "Consolas"
    r_toc_title.font.size = Pt(15)
    r_toc_title.font.bold = True
    r_toc_title.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    # Native auto-updating Word TOC field code
    p_toc = doc.add_paragraph()
    p_toc.paragraph_format.space_before = Pt(0)
    p_toc.paragraph_format.space_after = Pt(12)
    p_toc.paragraph_format.line_spacing = 1.15
    
    r1 = p_toc.add_run()
    r1._r.append(parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>'))
    r2 = p_toc.add_run()
    r2._r.append(parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> TOC \\o "1-2" \\h \\z \\u </w:instrText>'))
    r3 = p_toc.add_run()
    r3._r.append(parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="separate"/>'))
    r4 = p_toc.add_run()
    r4._r.append(parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>'))

    # Page break after Table of Contents
    doc.add_page_break()

    # =============================================================
    # PART 1: THE FOUNDATIONAL BEDROCK (MODULES 1-6) (PAGES 3-5)
    # =============================================================
    h_p1 = doc.add_heading("PART 1: The Foundational Bedrock: Modules 1 to 6 (0 to 1000 Elo)", level=1)
    h_p1.paragraph_format.page_break_before = False # First part after TOC page break
    add_p(doc, "Before an adult learner can touch a master workbook or Yusupov's Orange series, they must master the physical mechanics, movement geometry, tournament rulebook, and board vision that govern legal play. The following 6 foundational modules form the non-negotiable bedrock of chess competence:")

    mod_col_widths = [Inches(2.0), Inches(4.8)]

    # Module 1
    doc.add_heading("Module 1: The Board & The Setup (Foundational Mechanics | 6 Outcomes)", level=2)
    add_p(doc, "Students master chessboard orientation, coordinate fluency, piece recognition, and tournament-ready board setup from scratch:")
    m1_data = [
        ("Board Orientation", "Orient any physical chessboard accurately ('White on Right') in under 5 seconds."),
        ("Piece Identification", "Identify and name all six chess piece types confidently on sight."),
        ("Notation Symbols", "Read and write official algebraic notation piece symbols (K, Q, R, B, N) cleanly without errors."),
        ("Board Coordinates", "Locate any algebraic coordinate (such as e4 or f7) rapidly on an unmarked chessboard."),
        ("Initial Setup", "Arrange all 32 pieces independently on their correct starting squares before any game."),
        ("Setup Troubleshooting", "Diagnose and correct illegal starting board setups independently before clocks begin.")
    ]
    build_styled_table(doc, ["Core Outcome", "Mastery Standard & Verification Criteria"], m1_data, mod_col_widths)

    # Module 2
    doc.add_heading("Module 2: Piece Movements & Captures (Kinetic Piece Dynamics | 7 Outcomes)", level=2)
    add_p(doc, "Students learn how every piece moves, captures enemy units legally, navigates obstacles, and evaluates material point trades:")
    m2_data = [
        ("Rook Mechanics", "Maneuver Rooks accurately along open ranks and files to control lines and execute captures."),
        ("Bishop Mechanics", "Navigate light-squared and dark-squared Bishops along unobstructed diagonals with awareness of color binding."),
        ("Queen Mechanics", "Combine orthogonal and diagonal lines seamlessly to coordinate the Queen cleanly across active squares."),
        ("King Mechanics & Safety", "Step the King safely out of danger while avoiding squares controlled by enemy pieces."),
        ("Knight Mechanics", "Visualize and execute L-shaped Knight leaps cleanly across crowded boards."),
        ("Pawn Mechanics", "Advance pawns legally (initial two-square push, single advance, and diagonal capture) without illegal moves."),
        ("Piece Values", "Evaluate piece point totals mentally during real games to judge exchanges accurately (P=1, N=3, B=3, R=5, Q=9).")
    ]
    build_styled_table(doc, ["Core Outcome", "Mastery Standard & Verification Criteria"], m2_data, mod_col_widths)

    # Module 3 (Page 4)
    h_m3 = doc.add_heading("Module 3: Special Rules & The Concept of Check (Rule Mastery | 6 Outcomes)", level=2)
    h_m3.paragraph_format.page_break_before = True
    add_p(doc, "Students master tournament-legal special moves—promotion, castling, and en passant—plus calm, accurate defense against checks:")
    m3_data = [
        ("Pawn Promotion", "Promote pawns at the far rank into Queen, Rook, Bishop, or Knight smoothly under tournament rules."),
        ("Castling Rules", "Verify all four tournament conditions determining whether kingside or queenside castling is legal."),
        ("Castling Execution", "Execute kingside and queenside castling cleanly using proper two-step tournament King-first handling."),
        ("En Passant", "Recognize and apply the special en passant pawn capture legally on the immediate qualifying turn."),
        ("Identifying Check", "Spot every threat to either King immediately before reaching for any piece."),
        ("Escaping Check (CPR)", "Systematically test all three escapes out of check (CPR: Capture checker, Protect/block ray, Run/move King) whenever the King is attacked.")
    ]
    build_styled_table(doc, ["Core Outcome", "Mastery Standard & Verification Criteria"], m3_data, mod_col_widths)

    # Module 4
    doc.add_heading("Module 4: Game Terminations & Basic Endings (Game Conclusion | 7 Outcomes)", level=2)
    add_p(doc, "Students distinguish wins from draws cleanly and learn to finish games confidently with Queens and Rooks without accidental stalemates:")
    m4_data = [
        ("Concept of Checkmate", "Verify true checkmate accurately across any tactical or endgame finish."),
        ("Concept of Stalemate", "Recognize stalemate patterns early—both to avoid throwing away wins and to rescue tough games."),
        ("Checkmate vs. Stalemate", "Distinguish genuine checkmate from stalemate rapidly under tournament time pressure."),
        ("Other Draws", "Understand official tournament draw conditions (stalemate, insufficient material, threefold repetition, 50-move rule, and mutual agreement)."),
        ("Ladder Checkmate", "Convert two-Rook advantages cleanly without accidental stalemate using the coordinated Ladder technique."),
        ("Queen & King Mate", "Execute the King and Queen checkmate against a lone King cleanly under tournament clock conditions."),
        ("Single Rook Mate", "Drive an enemy King to the edge and deliver checkmate confidently with King and single Rook.")
    ]
    build_styled_table(doc, ["Core Outcome", "Mastery Standard & Verification Criteria"], m4_data, mod_col_widths)

    # Module 5 (Page 5)
    h_m5 = doc.add_heading("Module 5: Board Vision & Legal Play (Tactical Awareness | 4 Outcomes)", level=2)
    h_m5.paragraph_format.page_break_before = True
    add_p(doc, "Students build tournament scorekeeping habits, eliminate one-move piece blunders, and evaluate every exchange mathematically:")
    m5_data = [
        ("Game Recording", "Record complete tournament games legibly in standard algebraic notation for coach review and post-mortem analysis."),
        ("Hanging Pieces", "Scan the board consistently to capture free opponent pieces and eliminate one-move blunders."),
        ("Safe Captures", "Count attackers and defenders accurately before initiating any capture or combination."),
        ("Evaluating Trades", "Judge piece trades objectively on active value and board control rather than swapping automatically.")
    ]
    build_styled_table(doc, ["Core Outcome", "Mastery Standard & Verification Criteria"], m5_data, mod_col_widths)

    # Module 6
    doc.add_heading("Module 6: Single-Move Tactics (Tactical Operations | 4 Outcomes)", level=2)
    add_p(doc, "Students graduate into true tactical play by wielding the core weapons of chess: Forks, Pins, Skewers, and instant Checkmate patterns:")
    m6_data = [
        ("The Fork", "Spot and execute decisive Knight, Pawn, and major-piece forks hitting two targets simultaneously."),
        ("The Pin", "Wield absolute and relative pins to freeze key defenders and win material cleanly."),
        ("The Skewer", "Deploy long-range skewers across ranks, files, and diagonals to win high-value enemy pieces."),
        ("Mate-in-One", "Find forcing checkmates in one move swiftly and reliably in live games.")
    ]
    build_styled_table(doc, ["Core Outcome", "Mastery Standard & Verification Criteria"], m6_data, mod_col_widths)

    add_diagram(doc, "diag_beginner_modules.png", 1, "The Foundational Bedrock: Modules 1 to 6 Progression Flow (0 to 1000 Elo)", width_in=5.8)

    # =============================================================
    # PART 2: ACTIVE-LEARNING INFRASTRUCTURE (PAGES 6-7)
    # =============================================================
    doc.add_heading("PART 2: Technical Infrastructure & Active-Learning Environment", level=1)
    add_p(doc, "To succeed in solo self-study without external coaching, the improver must build an uncompromising physical and digital environment that eliminates superficial guessing and screen habits:")

    doc.add_heading("1. Strict Physical Tournament Board Discipline", level=2)
    add_bullet(doc, "Physical Board", "All tactical problem solving, chapter lecture replays, and calculation drills must occur on a full-sized physical board on your desk. Never calculate Yusupov exercises directly from a 2D screen or by casually glancing at diagrams.")
    add_bullet(doc, "Strict No-Touch Calculation Rule", "Under no circumstances may pieces be touched while analyzing candidate moves. Every candidate line must be calculated to conclusion entirely in the mind and committed to a paper notebook before any piece is physically moved.")
    add_bullet(doc, "Classical OTB Stamina", "Physical board training builds genuine visualization stamina, completely eradicating the amateur habit of 'clicking around to see if it works.'")

    doc.add_heading("2. ChessBase 5-Database Suite", level=2)
    add_p(doc, "All personal training data is partitioned into five dedicated ChessBase databases:")
    db_data = [
        ("My_Games.cbh", "Logs all personal 15+10 Rapid and classical tournament games. Every game receives an immediate engine-free human post-mortem before computer analysis."),
        ("Repertoire_White.cbh", "Houses the frozen Queen's Gambit opening tree (6-8 moves deep)."),
        ("Repertoire_Black.cbh", "Houses the locked Caro-Kann (vs 1.e4) and Slav Defense (vs 1.d4) opening trees."),
        ("My_Missed_Tactics.cbh", "Harvests every tactical blunder committed in your own games for automated spaced-repetition re-solving."),
        ("Yusupov_Retests.cbh", "Quarantines every Yusupov chapter test where score fell below 10/20 points for mandatory 7-day lockout re-testing.")
    ]
    build_styled_table(doc, ["Database (.cbh)", "Purpose & Operational Workflow"], db_data, [Inches(2.2), Inches(4.6)])

    # Subsection 3 on Page 7
    h_p2_3 = doc.add_heading("3. The Classical Opening Triad (6-8 Move MVTs)", level=2)
    h_p2_3.paragraph_format.page_break_before = True
    add_p(doc, "Opening theory is strictly frozen at 6-8 move minimum viable trees (MVTs) to eliminate opening-theory rabbit holes:")
    opening_data = [
        ("White", "Queen's Gambit (1.d4 d5 2.c4)", "Establishes classical space control, central tension, and master-level positional education."),
        ("Black vs 1.e4", "Caro-Kann Defense (1.e4 c6 2.d4 d5)", "Builds a rock-solid pawn structure, predictable pawn breaks (...c5, ...e5), and resilient endgame defense."),
        ("Black vs 1.d4 / 1.c4 / 1.Nf3", "Slav Defense (1.d4 d5 2.c4 c6)", "Harmonizes seamlessly with the Caro-Kann pawn spine, eliminating opening confusion while securing active piece play.")
    ]
    build_styled_table(doc, ["Side / Matchup", "Opening & Move Order", "Strategic Objective & Pedagogical Value"], opening_data, [Inches(1.8), Inches(2.3), Inches(2.7)])

    add_diagram(doc, "diag_baseline.png", 2, "Active-Learning Technical Foundation (Board, Databases & Opening Triad)", width_in=5.2)

    # =============================================================
    # PART 3: PHASE 1 BRIDGE (1000 -> 1550+ ELO) (PAGES 8-9)
    # =============================================================
    doc.add_heading("PART 3: Phase 1 — The Developing & Intermediate Bridge (1000 -> 1550+ Elo)", level=1)
    add_p(doc, "The #1 cause of failure in self-studying Yusupov is premature entry. Artur Yusupov labeled his Orange Series 'Fundamentals', but its actual diagnostic entry barrier is ~1500 FIDE. An adult learner who has just finished basic rules or sits at 1000-1350 Elo will score 4/20 or 6/20 on early tests, leading to severe demoralization and quitting within 3 weeks.")
    add_p(doc, "Phase 1 constructs the prerequisite multi-move tactical vocabulary, game flow, and endgame foundation over 4 structured months:")

    doc.add_heading("1. Month-by-Month Bridge Curriculum", level=2)
    bridge_data = [
        ("Month 1", "Multi-Move Tactical Motifs & Repertoire Lock", "Peter Giannatos, 'Everyone's First Chess Workbook' (Chapters 1-8)", "Master multi-move pins, forks, double attacks, skewers. Input and freeze Queen's Gambit, Caro-Kann, and Slav 6-8 move trees in ChessBase."),
        ("Month 2", "Game Flow, Classical Attacks & Basic Endgames", "Giannatos (Chapters 9-16) + Irving Chernev, 'Logical Chess: Move by Move' (Games 1-12 via ChessBase Replay Training, guess-the-move) + Jeremy Silman, 'Complete Endgame Course' (Part 2: Class E)", "Master discovered attacks, removing the guard, deflection. Analyze Games 1-12 on physical board. Master Class E endgame essentials."),
        ("Month 3", "Dynamic Calculation & Intermediate Endgames", "Giannatos (Chapters 17-23) + Chernev (Games 13-25) + Silman (Part 3: Class D)", "Clearance sacrifices, pawn promotion breakthroughs. Master Games 13-25. Master King & Pawn opposition and key squares."),
        ("Month 4", "Consolidation & The Diagnostic Gate", "Chernev (Games 26-33) + Woodpecker re-solve of all positions in 'My_Missed_Tactics.cbh'", "Complete master games 26-33. Achieve >= 90% solving accuracy across personal blunder database.")
    ]
    build_styled_table(doc, ["Month", "Focus Area", "Core Literature", "Key Deliverables & Action Items"], bridge_data, [Inches(0.9), Inches(1.8), Inches(2.2), Inches(1.9)])

    # Subsection 2 on Page 9
    h_p3_2 = doc.add_heading("2. The Phase 1 Diagnostic Gate (Readiness Verification)", level=2)
    h_p3_2.paragraph_format.page_break_before = True
    add_p(doc, "Before purchasing or opening Yusupov Orange Book 1, the player must pass this strict diagnostic gate:")
    add_callout(doc, "PHASE 1 DIAGNOSTIC GATE SPECIFICATION", [
        ("Gate Test", "Set up Chapter 1 of 'Build Up Your Chess 1' on the physical board under strict 60-minute exam conditions."),
        ("Passing Score", "Score >= 10/20 points using strict Soviet grading (0 credit if opponent defense missed)."),
        ("Outcome", "If passed: Unlocks Phase 2 (Tier 1 Orange). If failed: Spend 2 additional weeks re-solving Giannatos Chapters 10-23 and re-test on Chapter 2.")
    ], hex_bg="FFFBEB", hex_border="F59E0B", title_color=(0xB4, 0x53, 0x09))

    doc.add_paragraph().paragraph_format.space_after = Pt(4)

    add_callout(doc, "WHY ADULT IMPROVERS SUCCEED WITH THE BRIDGE", [
        ("Confidence Armor", "Entering Yusupov with 1550+ calculation strength transforms Yusupov tests from humiliating failure into an exhilarating intellectual challenge."),
        ("Physical Routine Established", "By Month 4, the habit of sitting at the physical board with a notebook and timer is automatic, removing resistance."),
        ("Zero Guessing", "Chernev teaches the 'why' behind master moves; Giannatos ingrains the tactical triggers; Silman ensures endgames are never lost by accident.")
    ], hex_bg="F0FDF4", hex_border="10B981", title_color=(0x04, 0x78, 0x57))

    # =============================================================
    # PART 4: 10-BOOK SYLLABUS ARCHITECTURE (PAGES 10-12)
    # =============================================================
    doc.add_heading("PART 4: The Complete 10-Book Syllabus Architecture (24-Month Roadmap)", level=1)
    add_p(doc, "Artur Yusupov's award-winning course spans 10 volumes, 216 instructional chapters, and 2,592 deeply annotated test problems divided into three progressive tiers:")

    # Tier 1 (Page 10)
    doc.add_heading("1. Tier 1: Fundamentals — The Orange Series (Months 5–12)", level=2)
    add_p(doc, "Target Rating: 1650-1950 Online / 1600-1700 FIDE. Four volumes executed chronologically:")
    build_metadata_strip(doc, [
        ("Timeline", "Months 5–12"),
        ("Target Rating", "1600–1700 FIDE (1650–1950 Online)"),
        ("Scope", "4 Books | 96 Ch | 1,152 Pos"),
        ("Pacing", "~3 Chapters / Month")
    ])
    t1_data = [
        ("Book 1", "Build Up Your Chess 1 — The Fundamentals (24 chapters, 288 exercises)", "Basic mating motifs, double attacks, opening principles, simple pawn endgames."),
        ("Book 2", "Boost Your Chess 1 — The Fundamentals (24 chapters, 288 exercises)", "King activity, outposts, weak pawns, knight vs bishop endgames, back-rank weaknesses."),
        ("Book 3", "Chess Evolution 1 — The Fundamentals (24 chapters, 288 exercises)", "Combining tactical motifs, open files, lead in development, rook endings."),
        ("Book 4", "Revision & Exam 1 — The Fundamentals (24 chapters, 288 exercises)", "Comprehensive diagnostic exercises consolidating all Tier 1 concepts; reveals remaining defects.")
    ]
    build_styled_table(doc, ["Book", "Volume & Scope", "Core Focus & Master Themes"], t1_data, [Inches(1.0), Inches(2.7), Inches(3.1)])
    
    add_callout(doc, "TIER 1 SUMMARY NOTE", [
        ("Tier 1 Total", "96 instructional chapters, 1,152 test positions solved on the physical board. Pacing: ~3 chapters per month.")
    ], hex_bg="F8FAFC", hex_border="CBD5E1")

    # Tier 2 & Tier 3 (Page 11)
    h_p4_t2 = doc.add_heading("2. Tier 2: Beyond the Basics — The Blue Series (Months 13–18)", level=2)
    h_p4_t2.paragraph_format.page_break_before = True
    add_p(doc, "Target Rating: 2050-2150 Online / 1850-1950 FIDE. Three volumes supplemented by positional strategy:")
    build_metadata_strip(doc, [
        ("Timeline", "Months 13–18"),
        ("Target Rating", "1850–1950 FIDE (2050–2150 Online)"),
        ("Scope", "3 Books | 72 Ch | 864 Pos"),
        ("Pacing", "~4 Chapters / Month")
    ])
    t2_data = [
        ("Book 5", "Build Up Your Chess 2 — Beyond the Basics (24 chapters, 288 exercises)", "Multi-move combinations, good and bad bishops, rook and pawn endings."),
        ("Book 6", "Boost Your Chess 2 — Beyond the Basics (24 chapters, 288 exercises)", "The initiative, pawn structures, exchange sacrifices, dynamic defense."),
        ("Book 7", "Chess Evolution 2 — Beyond the Basics (24 chapters, 288 exercises)", "Prophylactic thinking, weak complexes, complex minor piece endings.")
    ]
    build_styled_table(doc, ["Book", "Volume & Scope", "Core Focus & Master Themes"], t2_data, [Inches(1.0), Inches(2.7), Inches(3.1)])
    
    add_callout(doc, "TIER 2 SUPPLEMENT & PACING NOTE", [
        ("Positional Supplement", "Study Jeremy Silman's 'How to Reassess Your Chess (4th Ed)' in parallel to master imbalance evaluation."),
        ("Tier 2 Total", "72 chapters, 864 test positions. Pacing: ~4 chapters per month.")
    ], hex_bg="F8FAFC", hex_border="CBD5E1")

    # Tier 3 (also on Page 11)
    doc.add_heading("3. Tier 3: Mastery — The Green Series (Months 19–24+)", level=2)
    add_p(doc, "Target Rating: 2250-2400+ Online / 2100-2200+ FIDE. Three master-level volumes:")
    build_metadata_strip(doc, [
        ("Timeline", "Months 19–24+"),
        ("Target Rating", "2100–2200+ FIDE (2250–2400+ Online)"),
        ("Scope", "3 Books | 72 Ch | 864 Pos"),
        ("Pacing", "~4 Chapters / Month")
    ])
    t3_data = [
        ("Book 8", "Build Up Your Chess 3 — Mastery (24 chapters, 288 exercises)", "Deep calculation trees, pawn play in the endgame, quiet candidate moves."),
        ("Book 9", "Boost Your Chess 3 — Mastery (24 chapters, 288 exercises)", "Master prophylaxis ('what does opponent want?'), dynamic counter-play, bishop pairs."),
        ("Book 10", "Chess Evolution 3 — Mastery (24 chapters, 288 exercises)", "Grandmaster conversion technique, complex theoretical endgames, psychological toughness.")
    ]
    build_styled_table(doc, ["Book", "Volume & Scope", "Core Focus & Master Themes"], t3_data, [Inches(1.0), Inches(2.7), Inches(3.1)])
    
    add_callout(doc, "TIER 3 COMPETITIVE TRANSITION NOTE", [
        ("Competitive Transition", "Transition from online Rapid games to serious classical FIDE OTB weekend tournaments.")
    ], hex_bg="F0FDF4", hex_border="10B981", title_color=(0x04, 0x78, 0x57))

    # Figure 3: Full Roadmap Plate (Page 12)
    add_diagram(doc, "diag_yusupov_phases.png", 3, "The Complete Progression Continuum (Foundations -> Bridge -> Orange -> Blue -> Green)", width_in=5.8, page_break_before=True)

    # =============================================================
    # PART 5: 4-STEP EXAMINATION PROTOCOL & QUARANTINE (PAGES 13-14)
    # =============================================================
    doc.add_heading("PART 5: The 4-Step Chapter Examination Protocol & Quarantine System", level=1)
    add_p(doc, "Every single chapter across all 10 volumes must be executed under rigorous laboratory conditions. Adhering to this protocol is what separates successful masters from players who quit:")

    doc.add_heading("1. The 4-Step Examination Protocol", level=2)
    protocol_data = [
        ("Step 1", "30-Minute Physical Board Lecture", "Set up every diagram on the physical board. Manually play through master games and sample variations. Never scan moves casually from the printed page."),
        ("Step 2", "60-Minute 12-Problem Written Examination", "Set a 60-minute countdown timer. Hands off pieces! Write complete candidate variations, critical key moves, and the opponent's best defensive refutations down in a physical notebook."),
        ("Step 3", "Strict Soviet Grading Matrix", "Compare your written solutions against Yusupov's point rubric. Total score is out of 20 points. Cardinal Rule: Award ZERO points if the opponent's best defensive reply was missed, regardless of whether your first move was correct."),
        ("Step 4", "The 7-Day Quarantine Retest Rule", "Score >= 10/20 points: Chapter passed; advance to next chapter. Score < 10/20 points: FAILED. Quarantined in 'Yusupov_Retests.cbh' for exactly 7 days. Retest requires >= 16/20 to clear.")
    ]
    build_styled_table(doc, ["Protocol Step", "Activity & Time Allocation", "Execution Standard & Grading Rules"], protocol_data, [Inches(1.0), Inches(2.2), Inches(3.6)])

    add_diagram(doc, "diag_chapter_protocol.png", 4, "The Standardized 4-Step Chapter Protocol & 7-Day Quarantine Loop", width_in=5.6)

    # Section 2 on Page 14
    h_p5_2 = doc.add_heading("2. The Psychological Guard: Eliminating Self-Delusion", level=2)
    h_p5_2.paragraph_format.page_break_before = True
    add_p(doc, "Solo adult improvers routinely fall into the trap of looking at the solution and thinking 'I saw that move!' or 'I would have played that in a real game.'")
    add_callout(doc, "THE PSYCHOLOGICAL GUARD: THREE NON-NEGOTIABLE LAWS", [
        ("Ink is the Truth", "If a move or opponent defensive reply is not written in ink in your notebook, it does not exist. Period."),
        ("Embrace Low Scores as Diagnostics", "Scoring 8/20 is not a failure; it is objective medical proof of a calculation blind spot. It tells you exactly what to fix."),
        ("The 7-Day Quarantine Lockout", "Never re-test a failed chapter on the same day or the next day. Short-term visual memory will trick you into thinking you understand it. Only after 7 days does genuine conceptual calculation get tested.")
    ], hex_bg="FFFBEB", hex_border="F59E0B", title_color=(0xB4, 0x53, 0x09))

    # =============================================================
    # PART 6: DAILY & WEEKLY BLUEPRINT FOR BUSY ADULTS (PAGES 15-16)
    # =============================================================
    doc.add_heading("PART 6: Daily & Weekly Training Blueprint for Busy Adults", level=1)
    add_p(doc, "Self-study success depends on consistency rather than sporadic marathon sessions. The daily 75-90 minute routine is built around the enforced 80/20 training rule:")

    doc.add_heading("1. The Daily 75–90 Minute Active Circuit", level=2)
    circuit_data = [
        ("Block 1: Warmup & Pattern Ignition", "10 Min", "Solve 5-10 familiar speed tactical motifs in ChessBase or from 'My_Missed_Tactics.cbh' on screen. Purpose: Awaken visual cortex and prime pattern recognition without calculation strain."),
        ("Block 2: Deep Effortful Calculation", "45-50 Min", "Yusupov chapter master lecture or 6-12 test problems on the physical board. Strict hands-off discipline; all variations written down in notebook."),
        ("Block 3: Practical Play & Human Post-Mortem", "25-30 Min", "One 15+10 Rapid tournament game (Opening Triad only). Conduct an immediate engine-free human post-mortem in 'My_Games.cbh', followed by Stockfish blunder extraction into 'My_Missed_Tactics.cbh'.")
    ]
    build_styled_table(doc, ["Circuit Block", "Duration", "Core Activity & Execution Standard"], circuit_data, [Inches(2.2), Inches(1.1), Inches(3.5)])

    doc.add_heading("2. The Enforced 80/20 Training Split", level=2)
    split_data = [
        ("80% Active Effort", "Allocated strictly to effortful physical board calculation and serious 15+10 tournament play."),
        ("20% Review & Logging", "Allocated to engine-free post-mortem review and blunder database curation. Zero passive reading or opening video watching.")
    ]
    build_styled_table(doc, ["Allocation Share", "Operational Scope & Discipline Boundaries"], split_data, [Inches(2.0), Inches(4.8)])

    # Figure 5 placed directly with circuit & 80/20 split on Page 15
    add_diagram(doc, "diag_daily_session.png", 5, "Daily 75-90 Minute Active Training Circuit", width_in=5.5)

    # Subsection 3 & 4 on Page 16
    h_p6_3 = doc.add_heading("3. Weekly Schedule for Working Adults", level=2)
    h_p6_3.paragraph_format.page_break_before = True
    weekly_data = [
        ("Monday", "Yusupov Chapter Lecture", "30m board lecture setup + first 6 test problems written in notebook."),
        ("Tuesday", "Yusupov Chapter Exam", "Complete remaining 6 test problems under 30m timer + strict grading."),
        ("Wednesday", "Play & Error Review", "1x 15+10 Rapid game (Opening Triad) + deep human post-mortem in CBH."),
        ("Thursday", "Retests & Tactics", "Quarantine retests from 'Yusupov_Retests.cbh' + 30m speed solving."),
        ("Friday", "New Yusupov Chapter", "Next chapter lecture replay on physical board + notebook notation."),
        ("Saturday", "Classical Game / Exam", "60-min complete 12-problem exam or 1 serious 30+20 classical match."),
        ("Sunday", "Active Rest & Backup", "0-30m: Rest day. Watch master broadcasts, backup ChessBase databases.")
    ]
    build_styled_table(doc, ["Day", "Focus Area", "Core Activity & Methodology"], weekly_data, [Inches(1.1), Inches(2.0), Inches(3.7)])

    doc.add_heading("4. The 30-Minute Maintenance Protocol for Busy Days", level=2)
    add_p(doc, "When professional or personal obligations make 75-90 minutes impossible, never skip the day entirely. Execute this 30-minute maintenance routine:")
    add_callout(doc, "QUICK-REFERENCE CARD: 30-MINUTE EMERGENCY MAINTENANCE", [
        ("10 Min", "Solve 5 speed tactical puzzles from 'My_Missed_Tactics.cbh'."),
        ("20 Min", "Solve exactly 2-3 Yusupov exam problems on the physical board with written candidate variations.")
    ], hex_bg="F0FDF4", hex_border="10B981", title_color=(0x04, 0x78, 0x57))

    # =============================================================
    # PART 7: BURNOUT PREVENTION & FATIGUE (PAGE 17)
    # =============================================================
    doc.add_heading("PART 7: Solo Adult Burnout Prevention & Troubleshooting Playbook", level=1)
    add_p(doc, "Adult improvers face unique challenges: cognitive fatigue after work, busy schedules, and fragile chess egos. Here is how to diagnose and overcome the 4 fatal traps:")

    doc.add_heading("1. The Four Fatal Traps & Antidotes", level=2)
    trap_data = [
        ("Trap 1: The 'Orange Shock'\n(Early Demoralization)", "Starting Yusupov Orange at 1000-1350 Elo and scoring 4/20.", "Stop immediately. Complete Phase 0 (Modules 1-6) and Phase 1 Bridge (Giannatos + Chernev + Silman) to build 1550+ armor before resuming."),
        ("Trap 2: The 'Rush Trap'\n(Pacing Overload)", "Trying to finish 1 book per month. 24 chapters x 12 complex problems = 288 master positions. Rushing destroys retention.", "Adopt a sustainable pace of 1 chapter per 1.5 to 2 weeks. Finishing all 10 books in 24 months is a world-class achievement."),
        ("Trap 3: The 'Screen Trap'\n(Passive Skimming)", "Reading Yusupov on Kindle or tablet without setting up pieces. Yields zero visualization muscle.", "Board and notebook only. If the board is not set up, do not study."),
        ("Trap 4: The 'Engine Trap'\n(Instant Feedback Addiction)", "Checking Stockfish immediately after playing or solving. Destroys independent analytical confidence.", "Total engine ban. Identify errors with your own brain during human post-mortem first; turn on Stockfish only for the final 5 minutes to catch tactical oversights.")
    ]
    build_styled_table(doc, ["Fatal Solo Trap", "Root Psychological Cause", "Prescribed Systemic Antidote"], trap_data, [Inches(2.0), Inches(2.3), Inches(2.5)])

    doc.add_heading("2. Managing Cognitive Fatigue After Work", level=2)
    add_bullet(doc, "Morning Deep Work", "If possible, execute Block 2 (Yusupov calculation) in the morning for 45 minutes before work when your brain is sharp.")
    add_bullet(doc, "Evening Low-Friction Play", "Save Block 3 (15+10 Rapid game and post-mortem) for the evening.")
    add_bullet(doc, "Mental Freshness Rule", "Never attempt a Yusupov 12-problem exam when exhausted. Swap with game replay or missed tactics if cognitive energy is depleted.")

    # =============================================================
    # PART 8: CARDINAL RULES & 30-DAY LAUNCH (PAGE 18)
    # =============================================================
    doc.add_heading("PART 8: The Four Cardinal Rules & Immediate 30-Day Launch Checklist", level=1)
    add_p(doc, "Commit these non-negotiable principles to memory before beginning your chess study:")

    doc.add_heading("1. The Four Cardinal Rules of Chess Mastery", level=2)
    add_callout(doc, "THE FOUR CARDINAL RULES OF CHESS MASTERY", [
        ("Rule 1: Physical Board & Written Lines Only", "Candidate variations, candidate moves, and opponent defensive refutations must be recorded in ink before touching pieces."),
        ("Rule 2: Absolute 7-Day Quarantine Retest Honesty", "Scores below 10/20 must be logged into 'Yusupov_Retests.cbh' and locked for exactly 7 days. Never re-solve immediately after checking answers."),
        ("Rule 3: Enforce the 80/20 Training Split", "80% of weekly training time spent in active physical board calculation & Rapid play; exactly 20% in post-mortem review and blunder logging."),
        ("Rule 4: Maintain the Opening Triad Freeze", "Do not deviate into novel opening sidelines. Keep Queen's Gambit, Caro-Kann, and Slav trees locked at 6-8 moves until Tier 2 is cleared.")
    ], hex_bg="F8FAFC", hex_border="0F4C81", title_color=(0x0F, 0x4C, 0x81))

    doc.add_paragraph().paragraph_format.space_after = Pt(2)

    doc.add_heading("2. Immediate 30-Day Launch Action Items", level=2)
    launch_data = [
        ("Days 1-3", "Hardware & Environment Setup", "Set up physical tournament board on desk. Initialize ChessBase 5-database suite ('My_Games.cbh', 'Repertoire_White.cbh', 'Repertoire_Black.cbh', 'My_Missed_Tactics.cbh', 'Yusupov_Retests.cbh'). Purchase physical notebook and timer.", "[  ]"),
        ("Days 4-10", "Foundational Mastery Check (Modules 1-6)", "Audit Modules 1-6. Verify 5-second board orientation, 32-piece setup, coordinates fluency, castling/en passant legal checks, CPR defense against check, and K+Q / K+R checkmate execution.", "[  ]"),
        ("Days 11-20", "Opening Triad Lock & Bridge Tactical Ignition", "Input and save 6-8 move core skeleton trees in ChessBase: (1) Queen's Gambit (1.d4 d5 2.c4), (2) Caro-Kann (1.e4 c6 2.d4 d5), (3) Slav Defense (1.d4 d5 2.c4 c6). Solve Chapters 1-8 of Peter Giannatos's 'Everyone's First Chess Workbook' on the physical board.", "[  ]"),
        ("Days 21-30", "Bridge Phase Game Flow & Classical Play", "Replay Games 1-6 of Chernev's 'Logical Chess' via ChessBase Replay Training. Play 1x 15+10 Rapid tournament game every other day (Opening Triad only); conduct immediate human post-mortems and harvest all blunders into 'My_Missed_Tactics.cbh'.", "[  ]")
    ]
    build_styled_table(doc, ["Days", "Phase Focus", "Action Items & Execution Milestones", "Done"], launch_data, [Inches(1.0), Inches(1.8), Inches(3.4), Inches(0.6)])

    # Save document
    doc.save(DOCX_OUT)
    print(f"Successfully generated restructured document at {DOCX_OUT}")

    # Update Table of Contents via Word COM if available
    try:
        import win32com.client
        word = win32com.client.Dispatch("Word.Application")
        word.Visible = False
        abs_path = os.path.abspath(DOCX_OUT)
        wdoc = word.Documents.Open(abs_path)
        for toc in wdoc.TablesOfContents:
            toc.Update()
        wdoc.Save()
        wdoc.Close()
        word.Quit()
        print("Successfully refreshed Table of Contents with accurate page numbers via Word COM.")
    except Exception as e:
        print(f"Word COM TOC update note: {e}")

if __name__ == "__main__":
    generate_curriculum_document()
