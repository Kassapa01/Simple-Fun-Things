print("WELCOME TO MY COMPUTER QUIZ!")
playing=input("Do you want to play? ")
print(playing)


if playing.lower() != "yes":
    quit()
print("okay! Let's play :) ")
score = 0

answer = input("which world do you live? ")
if answer.lower() == "earth":
    print("Your answer is correct :) ")
    score+=1
    
else:
    print("oops :( Your answer is incorrect ")
    
    
answer = input("How many brains do you have? ")
if answer.lower() == "one":
    print("Your answer is correct :) ")
    score+=1
    
else:
    print("oops :( Your answer is incorrect ")
    
    
print("You got " +str(score) +" question correct!")