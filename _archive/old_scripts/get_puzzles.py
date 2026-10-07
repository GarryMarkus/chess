import csv
import random

db_path = 'sources/puzzle database/lichess_db_puzzle.csv/lichess_db_puzzle.csv'
puzzles = []

# We want 6-8 mating puzzles ranging from 1000 to 1800 rating
themes_wanted = ['mateIn1', 'mateIn2', 'mateIn3', 'smotheredMate', 'backRankMate', 'arabianMate', 'anastasiaMate', 'bodenMate', 'hookMate']

with open(db_path, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    count = 0
    for row in reader:
        themes = row['Themes'].split(' ')
        rating = int(row['Rating'])
        if any(t in themes for t in themes_wanted) and 800 <= rating <= 1800:
            puzzles.append(row)
            count += 1
            if count > 5000:
                break

puzzles.sort(key=lambda x: int(x['Rating']))
selected = puzzles[::len(puzzles)//10][:10]

for p in selected:
    print(f"Rating: {p['Rating']}, Themes: {p['Themes']}, FEN: {p['FEN']}, Moves: {p['Moves']}")

