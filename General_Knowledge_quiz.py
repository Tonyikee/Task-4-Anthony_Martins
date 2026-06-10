questions = ("What is the capital of France?",
             "What is the largest planet in our solar system?",
             "What is the chemical symbol for gold?",
             "Who painted the Mona Lisa?",
             "What is the capital city of Nigeria?",
             "Which river is widely recognized as the longest in the world?",
             "What is the official currency used in south africa?",
             "Zuma Rock, a famous natural monolith featured on one of Nigerias banknotes, is located in which state?",
             "Who is the first African to win the Nobel Prize in Literature?",
             "Which mountain is the highest in the world?")

options = (("A) London", "B) Berlin", "C) Paris", "D) Madrid"),
           ("A) Jupiter", "B) Saturn", "C) Mars", "D) Earth"),
           ("A) Go", "B) Au", "C) Ag", "D) Fe"),
           ("A) Vincent van Gogh", "B) Pablo Picasso",
            "C) Leonardo da Vinci", "D) Michelangelo"),
           ("A) Lagos", "B) Abuja", "C) Kano", "D) Ibadan"),
           ("A) Nile", "B) Amazon", "C) Yangtze", "D) Mississippi"),
           ("A) Rand", "B) Dollar", "C) Euro", "D) Pound"),
           ("A) Abuja", "B) Lagos", "C) Niger State", "D) Kaduna"),
           ("A) Wole Soyinka", "B) Nadine Gordimer",
            "C) Chimamanda Ngozi Adichie", "D) J.M.G. Le Clézio"),
           ("A) Mount Everest", "B) K2", "C) Kangchenjunga", "D) Lhotse")
           )

answers = ("C", "A", "B", "C", "B", "A", "A", "C", "A", "A")
guesses = []
score = 0
question_num = 0

for question in questions:
    print("-----------------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A, B, C, or D): ").upper()
    guesses.append(guess)

    if guess == answers[question_num]:
        score += 1
        print("CORRECT!")
    else:
        print("WRONG!")
        print(f"The correct answer is: {answers[question_num]}")

    question_num += 1

print("-----------------------------")
print("          RESULTS            ")
print("-----------------------------")

print("Answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()

print("Guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()

score = int(score / len(questions) * 100)
print(f"Your score is: {score}%")
