def calculate_love_score(name1, name2):
    true_letters = ["T", "R", "U", "E"]
    love_letters = ["L", "O", "V", "E"]

    combined_names = (name1 + name2).upper()

    love_bucket1 = ""
    for letter in true_letters:
        count = combined_names.count(letter)
        love_bucket1 += letter * count

    score1 = len(love_bucket1)

    love_bucket2 = ""
    for letter in love_letters:
        count = combined_names.count(letter)
        love_bucket2 += letter * count

    score2 = len(love_bucket2)

    score = int(str(score1) + str(score2))
    print(score)


# Pass whatever two names you type into the function's parameters
first_name = input("Enter first name: ")
second_name = input("Enter second name: ")
calculate_love_score(first_name, second_name)
