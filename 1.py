import json
import random
import time

# Load questions
with open("questions.json") as f:
    questions = json.load(f)

# ---------------- LEADERBOARD (TXT FILE) ----------------

def load_leaderboard():
    data = []
    try:
        with open("leaderboard.txt", "r") as f:
            for line in f:
                if line.strip():
                    name, score, ending = line.strip().split(",")
                    data.append({
                        "name": name,
                        "score": int(score),
                        "ending": ending
                    })
    except:
        pass
    return data


def save_leaderboard_entry(name, score, ending):
    with open("leaderboard.txt", "a") as f:
        f.write(f"{name},{score},{ending}\n")


def show_leaderboard():
    lb = load_leaderboard()
    lb = sorted(lb, key=lambda x: x["score"], reverse=True)

    print("\n🏆 LEADERBOARD (Top 5)")
    print("-" * 40)
    for i, p in enumerate(lb[:5], 1):
        print(f"{i}. {p['name']} | Score: {p['score']} | {p['ending']}")

# ---------------- ADAPTIVE LOGIC ----------------

def update_difficulty(current, correct):
    levels = ["easy", "medium", "hard"]
    i = levels.index(current)

    if correct and i < 2:
        i += 1
    elif not correct and i > 0:
        i -= 1

    return levels[i]

# ---------------- QUESTION ----------------

def ask_question(q, difficulty):
    print(f"\n[{difficulty.upper()}] {q['q']}")
    for i, opt in enumerate(q["options"], 1):
        print(f"{i}. {opt}")

    try:
        ans = int(input("Choose option: "))
        return q["options"][ans - 1] == q["ans"]
    except:
        print("Invalid input!")
        return False

# ---------------- STORY ----------------

def show_story(stage):
    scenes = {
        "start": "🏰 Welcome to the Python Adventure!",
        "forest": "🌲 You enter the Coding Forest...",
        "mountain": "🏔️ You climb the Debugging Mountain...",
        "dragon": "🐉 Final Boss: Python Dragon!",
        "win": "👑 You mastered Python and became KING!",
        "mid": "🧙 You survived and gained knowledge!",
        "lose": "💀 You got lost in bugs..."
    }
    print("\n" + scenes[stage])
    time.sleep(1)

# ---------------- GAME ----------------

def play_game():
    name = input("Enter your name: ")

    health = 3
    score = 0
    difficulty = "easy"
    correct_count = 0
    total = 0

    show_story("start")

    stages = ["forest", "mountain", "dragon"]

    for stage in stages:
        show_story(stage)

        for _ in range(2):
            if health <= 0:
                break

            q = random.choice(questions[difficulty])
            total += 1

            correct = ask_question(q, difficulty)

            if correct:
                print("✅ Correct! Moving forward...")
                correct_count += 1
                score += {"easy": 10, "medium": 20, "hard": 40}[difficulty]
            else:
                print(f"❌ Wrong! Correct answer: {q['ans']}")
                health -= 1
                print(f"❤️ Health: {health}")

            difficulty = update_difficulty(difficulty, correct)

        if health <= 0:
            break

    # ---------------- ENDING ----------------

    if health <= 0:
        ending = "Lost"
        show_story("lose")
    elif score >= 100:
        ending = "King"
        show_story("win")
    else:
        ending = "Survivor"
        show_story("mid")

    accuracy = (correct_count / total) * 100 if total else 0

    print("\n🎯 FINAL RESULT")
    print(f"Name: {name}")
    print(f"Score: {score}")
    print(f"Accuracy: {accuracy:.2f}%")
    print(f"Ending: {ending}")

    # Save to TXT leaderboard
    save_leaderboard_entry(name, score, ending)

# ---------------- MENU ----------------

def main():
    while True:
        print("\n=== ADAPTIVE ADVENTURE QUIZ ===")
        print("1. Start Game")
        print("2. View Leaderboard")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            play_game()
        elif choice == "2":
            show_leaderboard()
        elif choice == "3":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()