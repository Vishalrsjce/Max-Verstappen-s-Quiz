print ("Welcom to my Computer Quiz")
playing = input("do you wanna play ? ")

if playing.lower()!= "yes":
    quit()
print("Okie! lets play :)")
score = 0
answer = input("who is the formula 1 world champion at the year 2023?  ")
if answer.lower() == "max verstappen":
    print('Correct!')
    score += 1
else:
    print('Incorrect!')
print("Okie! lets play :)")
answer = input("who was max verstappen's teammate in 2023?  ")
if answer.lower() == "sergio perez":
    print('Correct!')
    score += 1
else:
    print('Incorrect!')
answer = input("Max Verstappen joined F1 at the age of ___?  ")
if answer.lower() == "17":
    print('Correct!')
    score += 1
else:
    print('Incorrect!')
answer = input("Max Verstappen joined F1 at the   2015 __________ Grand Prix?  ")
if answer.lower() == "australian":
    print('Correct!')
    score += 1
else:
    print('Incorrect!')
answer = input("Max Verstappen joined F1 with which team?  ")
if answer.lower() == "scuderia toro rosso":
    print('Correct!')
    score += 1
else:
    print('Incorrect!')
print("You got "+ str(score) + " questions correct!")
print("You got "+ str((score / 5) * 100) + "%.")

