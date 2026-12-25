from studybuddy.chains import make_flashcards, make_quiz


def run_flashcards(topic: str) -> None:
    print(f"\n=== Generating 5 Flashcards: {topic} ===\n")
    result = make_flashcards(topic, count=5)
    print(f"Topic: {result.topic} ({len(result.cards)} cards)\n")

    for i, card in enumerate(result.cards, start=1):
        print(f"Card {i}")
        print(f"  Q: {card.question}")
        print(f"  A: {card.answer}\n")


def run_quiz(topic: str) -> None:
    print(f"=== Generating 3-Question Quiz: {topic} ===\n")
    quiz = make_quiz(topic, count=3)
    score = 0

    for i, q in enumerate(quiz.questions, start=1):
        # Explicit safety check even after Pydantic validation
        assert 0 <= q.correct_index <= 3, f"Invalid correct_index: {q.correct_index}"
        assert len(q.options) == 4, f"Expected 4 options, got {len(q.options)}"

        print(f"Q{i}. {q.question}")
        for idx, opt in enumerate(q.options):
            print(f"   [{idx}] {opt}")

        while True:
            raw = input("Your answer (0-3): ").strip()
            if raw in {"0", "1", "2", "3"}:
                choice = int(raw)
                break
            print("Please enter a number between 0 and 3.")

        if choice == q.correct_index:
            print("Correct!\n")
            score += 1
        else:
            right_opt = q.options[q.correct_index]
            print(f"Wrong. Correct answer: [{q.correct_index}] {right_opt}")
            print(f"Why: {q.explanation}\n")

    print(f"=== Final Score: {score}/{len(quiz.questions)} ===")


if __name__ == "__main__":
    TOPIC = "Personal Finance Basics in India (SIP, Emergency Fund, and CIBIL Credit Score)"
    run_flashcards(TOPIC)
    run_quiz(TOPIC)