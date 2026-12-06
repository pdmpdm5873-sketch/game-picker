from games import games


# ① 새 함수: 이 key에서 게임과 답이 맞는지 True/False로 알려 줌
def matches(game, key, answers):
    value = game.get(key)
    if isinstance(value, list):
        # 리스트면: answers[key]가 value 안에 있는지 돌려주기
        return answers[key] in value
    else:
        # 리스트가 아니면: 원래처럼 == 로 비교한 결과 돌려주기
        return value == answers[key]


def score(game, answers):
    total = 0
    for key in answers:
        if matches(game, key, answers):  # ② 여기를 바꿈
            total += 1
    return total


def recommend(answers):
    ranked = sorted(games, key=lambda g: score(g, answers), reverse=True)
    return ranked[:3]


def reason(game, answers):
    matched = []
    for key in answers:
        if matches(game, key, answers):  # ③ 여기도 바꿈 (들여쓰기도 4칸으로 정리)
            matched.append(answers[key])
    return " · ".join(matched)
