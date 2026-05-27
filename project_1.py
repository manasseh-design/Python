import random
# list of questions
#store answers
questions = {
    "What is the keyword to define a function in Python?": "def",
    "What data type is used to store True and False values?":"boolean",
    "What is the correct file extension for Python files?":".py",
    "Which symbol is used to comment in Python?":"#",
    "What function is used to get input from the user?":"input",
    "How do you start a loop in Python?":"For",
    "What is the output of 2**3 in Python?":"8",
    "What keyword is used to import a module in Python?":"import",
    "What does len() function return?":"length",
    "What is the result of 10//3 in Python?":"3"
}


def python_trivia_game():
    questions_list = list(questions.keys())
    total_questions = 5
    score = 0
#randomly pick questions
    selected_questions = random.sample(questions_list, total_questions)
#ask the questions
    for idx, question in enumerate(selected_questions):
        print(f"{idx + 1}. {question}")
        user_answer= input("Your answer: ").lower().strip()

        correct_answer = questions[question]
#see if they are correct
        if user_answer == correct_answer.lower():
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong. correct answer is: {correct_answer}.\n")

#keep track of the score
#tell the user their score
    print(f"Game over! Your final score is: {score}/{total_questions}")


python_trivia_game()

