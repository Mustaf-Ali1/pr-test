


def get_positive_integer_input(question_string):
    user_input = input(question_string).strip()
    while not user_input.isdecimal():
        if user_input.lower() in ["q", "quit", "exit"]:
            return None
        print("Positive integers only please.")
        user_input = input(question_string)
    return int(user_input)

def powers_of_2(amount):
    p_of_2 = []
    for x in range(1, amount + 1):
        p_of_2.append(2 ** x)
    return p_of_2

keep_playing = True
while keep_playing:
    amount = get_positive_integer_input("How many powers of two would you like? ")
    if amount is not None:
        print(powers_of_2(amount))
        if input("Again? ").lower() not in ["y", "yes"]:
            keep_playing = False
    else:
        keep_playing = False
print("Goodbye!")