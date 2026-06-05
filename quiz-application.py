print("===== Python Quiz Application =====\n")

questions = [
    {
        "question": "What is the capital of India?",
        "options": ["a) Mumbai", "b) Delhi", "c) Kolkata", "d) Chennai"],
        "answer": "b"
    },

    {
        "question": "Which language is used for Python programming?",
        "options": ["a) Java", "b) C++", "c) Python", "d) HTML"],
        "answer": "c"
    },

    {
        "question": "What does CPU stand for?",
        "options": ["a) Central Processing Unit", "b) Computer Processing Unit", "c) Central Program Utility", "d) Control Processing Unit"],
        "answer": "a"
    },

    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["a) //", "b) <!-- -->", "c) #", "d) **"],
        "answer": "c"
    }
]

score = 0

for i, q in enumerate(questions, start=1):
    print(f"Question {i}: {q['question']}")

    for option in q["options"]:
        print(option)

    answer = input("Enter your answer: ").lower()

    if answer == q["answer"]:
        print("Correct Answer!\n")
        score += 1
    else:
        print("Wrong Answer!\n")

print("===== Quiz Finished =====")
print(f"Your Final Score: {score}/{len(questions)}")