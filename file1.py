
def ask (question,allowed):
    answer = input(question).lower()
    
    while answer not in allowed:
        print("please type any one of these",allowed)
        answer = input(question).lower()
    return answer

score = 0 

person_1= ask(" person 1 what time do u sleep - " ,["early" , "late"])
person_2= ask(" person 2 what time do u sleep - " ,["early" , "late"])


if person_1 == person_2:
    print("match")
    score += 1 
else :
    print(" possible clash")

person_1 = ask("person 1 How do u stay : ",["easy","messy"])
person_2 = ask("person 2 How do u stay : ",["easy","messy"])

if person_1 == person_2:
    print("match")
    score +=1
else:
    print("possible clash")

print("the match out of two is ",score)




