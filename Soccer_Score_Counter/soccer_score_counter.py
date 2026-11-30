goal = 5
mu = 0
barca = 0


while mu< goal and barca< goal:

    score = input("who score? (mu/barca) :")

    if score == "mu":
        mu += 1
    elif score == "barca":
        barca += 1
    else:
        print("plz type barca or mu")


    print (mu,barca)

if mu == goal:
    print("Mu won")
if barca == goal:
    print("barca won")
