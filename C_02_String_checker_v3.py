import sys, os

def clear():
    """Wipes the terminal screen clean."""
    # 'nt' is the internal name for Windows
    if os.name == 'nt':
        os.system('cls')
    # Otherwise, it's Mac or Linux
    else:
        os.system('clear')

clear()

# Check that users have entered a valid
# option based on a list
# Check that users have entered a valid
# option based on a list
def string_checker(Question, valid_ans=('yes', 'no')):

    error = f"\n\033[95m  [!] Please enter a valid option from the following list: {valid_ans}\033[0m\n"


    while True:

        user_response = input(Question).lower()

        for item in valid_ans:
            # check if the user response is a word in the list 
            if item == user_response:
                return item
            
            #check if the user response is the same if
            # The first  letter of an item in the list 
            elif user_response == item[0]:
                return item 
            
        #print error if user does not enter something that is vaild 
        print(error)
        

#Main routine goes here 

rps_list = ["rock", "paper", "scissors", "xxx"]

want_instructions = string_checker("\n\033[96m  [?] Do you want to see the instructions? \033[0m",)

print("|-You-chose-|", want_instructions)

user_choice = string_checker( "\n\033[97m  [#] choose: \033[0m ", rps_list)
print("|-You-choose-| ", user_choice) 
