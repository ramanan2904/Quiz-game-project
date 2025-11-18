print("*****************************")
print("***Wellcome to Quiz Game***")

question_bank=[
     {"text":"Which of the following is mutable in Python?","Answer":"A"},
     {"text":"Which of the following is used to handle exceptions in Python?","Answer":"B"},
     {"text":"Which keyword is used to create a function in Python?","Answer":"C"},
     {"text":"Which of the following is the correct way to write a comment in Python?","Answer":"C"},
     {"text":"Which of the following is not a Python data type?","Answer":"C"},
             
 ]
options=[["A.list","B.tuple","C.str","D.int"],
          ["A.do…catch","B.try…except","C.error…handle","D.throw…catch"],
          ["A.func","B.function","C.def","D.lambda"],
          ["A.// This is a comment","B.<!-- This is a comment -->","C.# This is a comment","D./* This is a comment */"],
          ["A.list","B.dict","C.array","D.set"]
 ]
score=0

def check_answer(guss_answer,correct_answer):
    if guss_answer==correct_answer:
        return True
    else:
        return False

for question in range(len(question_bank)):
    print("************************")
    print(question_bank[question]["text"])
    for i in options[question]:
        print(i)

        
         

    guss=input("Enter the value (A/b/C/D):").upper()
    is_correct=check_answer(guss,question_bank[question]["Answer"])
    if is_correct:
        print("Correct Answer")
        score +=1
    else:
        print("Incorrect Answer")
        print(f"The correct answer is {question_bank[question]['Answer']}")
        
    print(f"Your current score is {score}/{question+1}")        
            
print(f"Your have given{score} correct answer")
print(f"Your score is {(score/len(question_bank))*100}%")
    





