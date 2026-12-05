from games import games

def score(game, answers):
    total = 0
    for key in answers:
        if game.get(key) == answers[key]:
            total += 1
    return total

def recommend(answers):
    ranked = sorted(games, key=lambda g: score(g, answers), reverse=True)
    return ranked[:3]

def reason(game, answers):
    matched = []
    for key in answers:
     if game.get(key) == answers[key]:
         matched.append(answers[key])
    return " · ".join(matched)