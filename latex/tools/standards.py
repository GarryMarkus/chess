"""
Canonical branding, anonymization, and quality-gate patterns shared across
PGN linters, curriculum auditors, TeX verifiers, and course builders.
"""

import re
from typing import List, Tuple

AUTHOR_CREDIT = "Garry Markus"
ANNOTATOR_TAG = "Chess Analysis"

# Source author names strictly forbidden in exported PGNs, prose, and titlepages
FORBIDDEN_AUTHOR_PATTERNS: List[Tuple[str, str]] = [
    (r"\bYusupov\b", "Author name 'Yusupov'"),
    (r"\bLakdawala\b", "Author name 'Lakdawala'"),
    (r"\bGiannatos\b", "Author name 'Giannatos'"),
    (r"\bChernev\b", "Author name 'Chernev'"),
    (r"\bIrving\b", "Author name 'Irving'"),
    (r"\bRamesh\b", "Author name 'Ramesh'"),
]

# Source publisher names strictly forbidden in exported content
FORBIDDEN_PUBLISHER_PATTERNS: List[Tuple[str, str]] = [
    (r"\bQuality\s+Chess\b", "Publisher name 'Quality Chess'"),
    (r"\bEveryman\s+Chess\b", "Publisher name 'Everyman Chess'"),
    (r"\bBatsford\s+Chess\b", "Publisher name 'Batsford Chess'"),
    (r"\bNew\s+In\s+Chess\b", "Publisher name 'New In Chess'"),
]

# Source book titles and series branding forbidden in exported content
FORBIDDEN_BOOK_TITLE_PATTERNS: List[Tuple[str, str]] = [
    (r"\bBuild\s+up\s+your\s+Chess\b", "Book title 'Build up your Chess'"),
    (r"\bBoost\s+your\s+Chess\b", "Book title 'Boost your Chess'"),
    (r"\bPlay\s+the\s+London\s+System\b", "Book title 'Play the London System'"),
    (r"\b1\s*d6\s*[-–—]\s*Move\s+by\s+Move\b", "Book title '1 d6 - Move by Move'"),
    (r"\bEveryone[\'\u2019]s\s+First\s+Chess\s+Workbook\b", "Book title 'Everyone's First Chess Workbook'"),
    (r"\bLogical\s+Chess\b", "Book title 'Logical Chess'"),
    (r"\bImprove\s+Your\s+Chess\s+Calculation\b", "Book title 'Improve Your Chess Calculation'"),
]

# Non-standard / typo branding tokens
FORBIDDEN_BRAND_ARTIFACT_PATTERNS: List[Tuple[str, str]] = [
    (r"\bCurriculum\s+Edition\b", "Extraneous series subtitle 'Curriculum Edition'"),
    (r"\bGarryMarkus\b", "Spaceless 'GarryMarkus' (must be 'Garry Markus')"),
]

FORBIDDEN_GLOBAL_PATTERNS: List[Tuple[str, str]] = (
    FORBIDDEN_AUTHOR_PATTERNS
    + FORBIDDEN_BOOK_TITLE_PATTERNS
    + [(r"\bGarryMarkus\b", "Non-standard 'GarryMarkus' token")]
)

RE_FORBIDDEN_AUTHORS = re.compile(
    r"\b(Yusupov|Artur|Lakdawala|Cyrus|Giannatos|Chernev|Irving|Ramesh)\b",
    re.IGNORECASE,
)
RE_FORBIDDEN_HEADER_AUTHORS = re.compile(
    r"\b(Yusupov|Lakdawala|Giannatos|Chernev|Irving|Ramesh)\b",
    re.IGNORECASE,
)
RE_FORBIDDEN_PUBLISHERS = re.compile(
    r"\b(Quality\s+Chess|Everyman\s+Chess|Batsford\s+Chess|New\s+In\s+Chess)\b",
    re.IGNORECASE,
)
RE_FORBIDDEN_BOOK_TITLES = re.compile(
    "|".join(pat for pat, _ in FORBIDDEN_BOOK_TITLE_PATTERNS),
    re.IGNORECASE,
)
