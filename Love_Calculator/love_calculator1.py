true_letters =["T","R","U","E"]
love_letters =["L","O","V","E"]

name1 = input("you boy friend name")
name2 = input("you girlfriend name")


love_bucket1= ""

for letter in true_letters:
    if letter in name1.upper():
        love_bucket1 += letter
print(love_bucket1)

score1 = len(love_bucket1)
# score1 = text.count(str(len(love_bucket1)))

love_bucket2= ""

for letter in love_letters:
    if letter in name2.upper():
        love_bucket2 += letter

print(love_bucket2)

score2 = len(love_bucket2)
# score2 = text.count(str(len(love_bucket2)))

print(score1)
print(score2)

score = int(str(score1) + str(score2))


def love_score(score):
    print(f"your love score {score} out of 44 ")


love_score(score)