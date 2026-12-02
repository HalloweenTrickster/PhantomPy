from pathlib import Path
from rapidfuzz import process, fuzz

FPQ = Path(__file__).parent / "nodes" / "QANodes" / "questions"
FPA = Path(__file__).parent / "nodes" / "QANodes" / "answers"

questions = []
answers = []
usrin = ""

def grabData():
    global questions, answers

    with open(FPQ, 'r', encoding='utf-8') as file:
        questions = [line.strip().lower() for line in file.readlines()]
    with open(FPA, 'r', encoding='utf-8') as file:
        answers = [line.strip() for line in file.readlines()]

    if len(questions) != len(answers):
        print("WARNING: Questions and Answers nodes out of sync!")


def answer(index):
    print(answers[index])


def failRespond():
    print("I'm not too sure what I should respond with.")

    usrin2 = input("Type: ").strip()

    with open(FPQ, 'a') as file:
        file.write("\n" + usrin)

    with open(FPA, "a") as file:
        file.write("\n" + usrin2)


def questionCheck():
    print(f'The user has asked "{usrin}".')
    print('Let me check if I can answer the question...')
    if usrin in questions:
        print(f"The answer is in the exact match category. So i'll proceed.\n")
        index = questions.index(usrin)
        answer(index)
    else:
        match = process.extractOne(usrin, questions, scorer=fuzz.ratio)

        print(f"The answer is not in the exact match category.")
        print(f"I'll check if there's a best answer match.")

        if match and match[1] >= 75:
            print(f"I found an answer with a score higher than 75. So i'll proceed.\n")
            print(f"Confidence: {match[1]:.1f}%")
            answer(match[2])
        else:
            print(f"I can't find an answer to the user's question.")
            print(f"I'll move to my learn loop.")
            failRespond()

while True:

    grabData()

    usrin = input(">> ").strip().lower()

    questionCheck()