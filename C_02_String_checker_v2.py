# Check that users have entered a valid
# option based on a list
# Check that users have entered a valid
# option based on a list
def string_checker(user_response, valid_ans):
    while True:

        user_response = user_response.lower()

        for item in valid_ans:
            # check if the user response is a word in the list 
            if item == user_response:
                return item
            
            #check if the user response is the same if
            # The first  letter of an item in the list 
            elif user_response == item[0]:
                return item 

        return "invalid"


# Automated testing is below in the form (test_case, expected_value)
to_test = [
    ("Rock", "rock"),
    ("PAPER", "paper"),
    ("R", "rock"),
    ("P", "paper"),
    ("S", "scissors"),
    ("XXX", "xxx"),
    ("X", "xxx"),
    ("random", "invalid"),
]

# run tests!
for item in to_test:
    # retrieve test case and expected value
    case = item[0]
    expected = item[1]

    # get actual value (ie: test ticket function)
    actual = string_checker(case, ["rock", "paper", "scissors", "XXX"])

    # compare actual and expected and output pass / fail
    if actual == expected:
        print(f" ✅✅✅Passed! Case: {case}, expected: {expected}, received: {actual} ✅✅✅")
    else:
        print(f"❌❌❌ Failed! Case: {case}, expected: {expected}, received: {actual} ❌❌❌")


