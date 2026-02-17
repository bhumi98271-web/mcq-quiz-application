questions=[{"question":"what is the output of print(2+3)?",
            "options":["A. 23","B. 5","C. 12","D. 10"],
            "Answer":"B"},
            {
            "question":"what keyword is used to define function in python?",
            "options":["A. void","B. print()","C. def","D. define"],
            "Answer":"C"
            },
            {
            "question":"python is which programming language?",
            "options":["A. prosedual","B. object oriented","C. stuctural","D. none of the above"],
            "Answer":"B"
            },
            {
            "question":"which datatype is mutable?",
            "options":["A. tuple","B. list","C. string","D. dictionary"],
            "Answer":"B"
            },
            {
            "question":"what is the output of print(type(10))?",
            "options":["A. int","B. <class 'int'>","C. number","D. error"],
            "Answer":"B"
            }]

def start_quiz():
    score=0
    print("-------------WELLCOME TO MINI QUIZ APP-----------------")
    for i in range(len(questions)):
        print(f"Q{i+1}. {questions[i]['question']}")
        for option in questions[i]['options']:
            print(option)
        user_answer=input("Enter your answer from (A/B/C/D): ").upper()
        if user_answer==questions[i]['Answer']:
            print("correct answer\n")
            score+=1
        else:
            print("Wrong answer")
            print(f"correct answer: {questions[i]['Answer']}")
    show_result(score)

def show_result(score):
    print("--------Result--------")
    print(f"Total questions:{len(questions)}")
    print(f"Your Score:{score}")
    percentage=(score/len(questions))*100
    print(f"Percentage: {percentage}%")
    if percentage>=60:
        print("Status: passed")
    else:
        print("Status: Failed")

start_quiz()
