# 질문 목록: key마다 질문 문장과 선택지
# 선택지 글자는 아래 games의 값과 똑같아야 점수가 올라간다
questions = {
    "mode": {
        "text": "누구랑 해?",
        "options": ["혼자", "같이"],
    },
    "time": {
        "text": "얼마나 할 거야?",
        "options": ["킬링타임", "장기플레이"],
    },
    "difficulty": {
        "text": "난이도는?",
        "options": ["쉬움", "보통", "어려움"],
    },
    "story": {
        "text": "스토리 중요도는?",
        "options": ["스토리 중심", "게임플레이 중심"],
    },
    "genre": {
        "text": "장르는?",
        "options": ["로그라이크", "샌드박스", "RPG", "FPS", "어드벤처"],
    },
}

# 게임 데이터: 게임 하나 = 딕셔너리 하나
games = [
    # 1. 로그라이크 (5개)
    {
        "name": "Hades",
        "mode": "혼자",
        "time": "킬링타임",
        "difficulty": "어려움",
        "story": "게임플레이 중심",
        "genre": "로그라이크",
    },
    {
        "name": "Slay the Spire",
        "mode": "혼자",
        "time": "킬링타임",
        "difficulty": "어려움",
        "story": "게임플레이 중심",
        "genre": "로그라이크",
    },
    {
        "name": "Dead Cells",
        "mode": "혼자",
        "time": "킬링타임",
        "difficulty": "어려움",
        "story": "게임플레이 중심",
        "genre": "로그라이크",
    },
    {
        "name": "The Binding of Isaac: Rebirth",
        "mode": "혼자",
        "time": "킬링타임",
        "difficulty": "어려움",
        "story": "게임플레이 중심",
        "genre": "로그라이크",
    },
    {
        "name": "Balatro",
        "mode": "혼자",
        "time": "킬링타임",
        "difficulty": "보통",
        "story": "게임플레이 중심",
        "genre": "로그라이크",
    },

    # 2. 샌드박스 (5개)
    {
        "name": "Stardew Valley",
        "mode": "같이",
        "time": "장기플레이",
        "difficulty": "쉬움",
        "story": "게임플레이 중심",
        "genre": "샌드박스",
    },
    {
        "name": "Minecraft",
        "mode": "같이",
        "time": "장기플레이",
        "difficulty": "쉬움",
        "story": "게임플레이 중심",
        "genre": "샌드박스",
    },
    {
        "name": "Terraria",
        "mode": "같이",
        "time": "장기플레이",
        "difficulty": "보통",
        "story": "게임플레이 중심",
        "genre": "샌드박스",
    },
    {
        "name": "Animal Crossing: New Horizons",
        "mode": "혼자",
        "time": "장기플레이",
        "difficulty": "쉬움",
        "story": "게임플레이 중심",
        "genre": "샌드박스",
    },
    {
        "name": "Factorio",
        "mode": "같이",
        "time": "장기플레이",
        "difficulty": "어려움",
        "story": "게임플레이 중심",
        "genre": "샌드박스",
    },

    # 3. RPG (5개)
    {
        "name": "The Witcher 3: Wild Hunt",
        "mode": "혼자",
        "time": "장기플레이",
        "difficulty": "보통",
        "story": "스토리 중심",
        "genre": "RPG",
    },
    {
        "name": "Elden Ring",
        "mode": "혼자",
        "time": "장기플레이",
        "difficulty": "어려움",
        "story": "게임플레이 중심",
        "genre": "RPG",
    },
    {
        "name": "Persona 5 Royal",
        "mode": "혼자",
        "time": "장기플레이",
        "difficulty": "보통",
        "story": "스토리 중심",
        "genre": "RPG",
    },
    {
        "name": "Baldur's Gate 3",
        "mode": "같이",
        "time": "장기플레이",
        "difficulty": "어려움",
        "story": "스토리 중심",
        "genre": "RPG",
    },
    {
        "name": "Cyberpunk 2077",
        "mode": "혼자",
        "time": "장기플레이",
        "difficulty": "보통",
        "story": "스토리 중심",
        "genre": "RPG",
    },

    # 4. FPS (5개)
    {
        "name": "Overwatch 2",
        "mode": "같이",
        "time": "킬링타임",
        "difficulty": "보통",
        "story": "게임플레이 중심",
        "genre": "FPS",
    },
    {
        "name": "Valorant",
        "mode": "같이",
        "time": "킬링타임",
        "difficulty": "어려움",
        "story": "게임플레이 중심",
        "genre": "FPS",
    },
    {
        "name": "Doom Eternal",
        "mode": "혼자",
        "time": "킬링타임",
        "difficulty": "어려움",
        "story": "게임플레이 중심",
        "genre": "FPS",
    },
    {
        "name": "Counter-Strike 2",
        "mode": "같이",
        "time": "킬링타임",
        "difficulty": "어려움",
        "story": "게임플레이 중심",
        "genre": "FPS",
    },
    {
        "name": "Apex Legends",
        "mode": "같이",
        "time": "킬링타임",
        "difficulty": "어려움",
        "story": "게임플레이 중심",
        "genre": "FPS",
    },

    # 5. 어드벤처 (5개)
    {
        "name": "The Legend of Zelda: Breath of the Wild",
        "mode": "혼자",
        "time": "장기플레이",
        "difficulty": "보통",
        "story": "게임플레이 중심",
        "genre": "어드벤처",
    },
    {
        "name": "Hollow Knight",
        "mode": "혼자",
        "time": "장기플레이",
        "difficulty": "어려움",
        "story": "게임플레이 중심",
        "genre": "어드벤처",
    },
    {
        "name": "It Takes Two",
        "mode": "같이",
        "time": "장기플레이",
        "difficulty": "쉬움",
        "story": "스토리 중심",
        "genre": "어드벤처",
    },
    {
        "name": "Ori and the Will of the Wisps",
        "mode": "혼자",
        "time": "킬링타임",
        "difficulty": "보통",
        "story": "스토리 중심",
        "genre": "어드벤처",
    },
    {
        "name": "Detroit: Become Human",
        "mode": "혼자",
        "time": "장기플레이",
        "difficulty": "쉬움",
        "story": "스토리 중심",
        "genre": "어드벤처",
    },
]