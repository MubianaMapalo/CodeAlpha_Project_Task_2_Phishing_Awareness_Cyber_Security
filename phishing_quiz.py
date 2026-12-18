"""
Phishing Awareness Quiz
Simple Python quiz on phishing attacks
Author: Mapalo Mubiana
Class Task 2 - Cyber Security
"""

def show_welcome():
    print("=" * 50)
    print("   PHISHING AWARENESS QUIZ")
    print("   Class Task 2 - Cyber Security")
    print("=" * 50)
    print("\nAnswer each question by typing A, B, or C.\n")


def ask_question(number, question, options, correct):
    print(f"Question {number}: {question}")
    for key, value in options.items():
        print(f"  {key}) {value}")
    
    answer = input("\nYour answer: ").strip().upper()
    
    if answer == correct:
        print("✓ Correct!\n")
        return 1
    else:
        print(f"✗ Wrong. The correct answer is {correct}.\n")
        return 0


def main():
    show_welcome()
    score = 0
    total = 5

    # Question 1
    score += ask_question(
        1,
        "What is phishing?",
        {
            "A": "A type of computer virus",
            "B": "Tricking people into revealing sensitive information",
            "C": "A method of encrypting files"
        },
        "B"
    )

    # Question 2
    score += ask_question(
        2,
        "What is smishing?",
        {
            "A": "Phishing through SMS or text messages",
            "B": "Phishing through phone calls",
            "C": "Phishing through email only"
        },
        "A"
    )

    # Question 3
    score += ask_question(
        3,
        "Which of these is a warning sign of a phishing email?",
        {
            "A": "A known contact using their usual email",
            "B": "Urgent or threatening language",
            "C": "A message from your official company portal"
        },
        "B"
    )

    # Question 4
    score += ask_question(
        4,
        "Does HTTPS always mean a website is safe and genuine?",
        {
            "A": "Yes, HTTPS guarantees the site is real",
            "B": "No, fake websites can also use HTTPS",
            "C": "Only if the padlock is green"
        },
        "B"
    )

    # Question 5
    score += ask_question(
        5,
        "What should you do if you receive a suspicious link?",
        {
            "A": "Click it to check if it is real",
            "B": "Forward it to friends for their opinion",
            "C": "Verify the sender through a trusted channel first"
        },
        "C"
    )

    # Results
    print("=" * 50)
    print(f"  Your score: {score}/{total}")
    
    if score == total:
        print("  Excellent! You understand phishing well.")
    elif score >= 3:
        print("  Good job! Review the ones you missed.")
    else:
        print("  Keep learning — awareness is the best defence.")
    
    print("=" * 50)
    print("\nRemember: Stop • Check • Verify • Report")


if __name__ == "__main__":
    main()
