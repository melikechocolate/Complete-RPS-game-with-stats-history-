# Check that users have entered a valid
# option based on a list
# Check that users have entered a valid
# option based on a list

# make text bold 
BOLD = '\033[1m'
END = '\033[0m'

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
#------------------------------------------------------------


def instructions():
    """gives instructions"""

    print(f"""
        {BOLD}============================== {END}  
            **** Instructions ****         
        ------------------------------
         To Start choose a number of
        rounds (or play infinite mode)
        ------------------------------
        Then to play against computer.
          you need to pick R (Rock)
           P (paper) S (Scissors)
        ------------------------------
           The rules are as follows:
                
         o   [PAPER BEATS ROCK]

         o  [ROCK BEATS SCISSORS]

         o  [SCISSORS BEATS PAPER]   
        ------------------------------
                Good Luck              
        {BOLD}============================== {END}       
    """)
#------------------------------------------------------------


print(f"{BOLD}           Rock | Paper | Scissors | GAME| {END}")
print(f"{BOLD}✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ {END}")


want_instructions = string_checker("\n\033[96m  [?] Do you want to see the instructions? \033[0m",)

if want_instructions == "yes":
    instructions()

print("progem continues")