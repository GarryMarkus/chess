# Chess Booklet Automated Extraction and Verification Workflow

Every new chapter must go through this strict automated pipeline to ensure 100% accuracy of all chess diagrams.

## Step 0: Inspect How Diagrams Are Stored
Check the source PDF. If diagrams are vector or fonts, use PyMuPDF get_text or get_drawings. If they are raster images (like in Chapter 1), use OpenCV.

## Step 1: Code-Based Extraction
Run python tools/extract_diagrams.py.
This script detects every chessboard using Hough lines and grid logic, crops it into 64 squares, and uses 1-NN template matching (against 	ools/piece_templates/) to classify pieces. Low-confidence matches must be flagged. It outputs 	ools/extracted_fens.json.

## Step 2: Independent Second Read
Perform an independent visual read of the zoomed diagrams without looking at Step 1.
Create diagrams.json as the ground truth candidate.

## Step 3 & 4: Chess Validity and Move-Text Replay
Run python tools/validate_fens_clean.py.
Replay every move sequence (and parenthesised variation) using python-chess.
Identify if any illegal moves occur. Distinguish between OCR errors, transcription errors, and genuine errors in the original book.

## Step 5: Round-Trip Render Check
Generate the final diagrams using python make_diagrams.py. Visually cross-check the output PNGs against the source crops.

## Step 6: Gate and Report
Run python tools/gate_and_report.py.
This compares Step 1 and Step 2, checks chess validity, and creates erification_report.md.
Any diagram that fails any check is logged in 
eeds_human.md.
Only diagrams with PASS status are inserted into the booklet.

## Step 7: Regression Testing
Always re-run Chapter 1 as the regression suite. The pipeline must reproduce Chapter 1's ground-truth diagrams.json exactly.
