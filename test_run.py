import games, recommend
print(games.__file__)
print(recommend.__file__)
print(games.games[0]["genre"])
print(hasattr(recommend, "matches"))
from recommend import recommend, reason

answers = {
    "mode": "혼자",
    "time": "킬링타임",
    "difficulty": "어려움",
    "story": "게임플레이 중심",
    "genre": "액션",
}
for g in recommend(answers):
    print(g["name"], "-", score_text := reason(g, answers))




from games import games, questions

for game in games:
    for key in questions:
        value = game[key]
        if isinstance(value, list):
            for v in value:
                # v가 questions[key]["options"]에 없으면 오타 의심 출력
                if v not in questions[key]["options"]:
                    print(f"오타 의심: {game['name']} - {key}: {v}")
        else:
            # value가 questions[key]["options"]에 없으면 오타 의심 출력
            if value not in questions[key]["options"]:
                print(f"오타 의심: {game['name']} - {key}: {value}")

