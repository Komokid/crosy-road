import os

LEADERBOARD_FILE = os.path.join(os.path.dirname(__file__), "leaderboard.txt")

def load_scores():
    """Load all scores from the leaderboard file.
    Returns a list of (name, score) tuples sorted by score descending."""
    scores = []
    if not os.path.exists(LEADERBOARD_FILE):
        return scores
    with open(LEADERBOARD_FILE, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.rsplit(",", 1)
            if len(parts) == 2:
                name = parts[0].strip()
                try:
                    sc = int(parts[1].strip())
                    scores.append((name, sc))
                except ValueError:
                    pass
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores

def save_score(name, score):
    """Append a new score entry to the leaderboard file."""
    with open(LEADERBOARD_FILE, "a") as f:
        f.write(f"{name},{score}\n")

def get_top_scores(n=5):
    """Return the top N scores as a list of (name, score) tuples."""
    return load_scores()[:n]

def format_leaderboard(n=5):
    """Return a formatted string of the top N scores for display."""
    top = get_top_scores(n)
    if not top:
        return "No scores yet!"
    lines = []
    for i, (name, sc) in enumerate(top, 1):
        lines.append(f"{i}. {name} - {sc}")
    return "\n".join(lines)
