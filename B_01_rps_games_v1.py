import sys, os, random 
 
# make text bold 
BOLD = '\033[1m'
END = '\033[0m'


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

    error = f"\n\033[91m  [!] Please enter a valid option from the following list: {valid_ans}\033[0m\n"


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


# Check that users have entered a valid
# option based on a list
def int_check(Question):
    while True:

        error = "\n\033[91m  [!] Please enter an integer that is 1 or more. \033[0m\n"

        to_check = input(Question)

        # check for infinite mode 
        if to_check == "":
            return "Infinite"

        try:

            response = int(to_check)

            #checks that the number is more than / equal to 13 
            if response < 1: 
                print(error)
            
            else :
                return response
            
        except ValueError:
            print(error)

#------------------------------------------------------------
#compares and users / choice 
# (win, lose or tie)
def rps_compare(user, comp):

    # if the user and the computer choice is the same, it's a tie
    if user == comp:
        result = "tie"

    elif user == "paper" and comp == "rock":
        result = "win"
    elif user == "scissors" and comp == "paper":
        result = "win"
    elif user == "rock" and comp == "scissors":
        result = "win"


    # if its
    else:
        result = "lose"

    return result
#----------------------------------------------------------------

# Main Routine Starts Here 

# Intialise game varibles
mode = "\033[90m REGULAR\033[0m"
rounds_played = 0


rps_list = ["rock", "paper", "scissors", "xxx"]



print(f"{BOLD}           Rock | Paper | Scissors | GAME| {END}")
print(f"{BOLD}✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ {END}")

# Instuctions 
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
\033[90m Good Luck! \033[0m                     
{BOLD}============================== {END}       
    """)

want_instructions = string_checker("\n\033[96m  [?] Do you want to see the instructions? \033[0m",)

if want_instructions == "yes":
    instructions()

# Ask user for number of rounds / infinite mode 
num_rounds = int_check(f"\n{BOLD} [?] How many rounds would you like? Push <enter> for infinite mode: {END}")

# Game Loop starts here 


if num_rounds == "Infinite":
    mode = "Infinite"
    num_rounds = 2

 
# Game Loop ends here
while rounds_played < num_rounds:
   
   if mode == "Infinite":
       rounds_heading = f"\n{BOLD} Round {rounds_played +1}{END} (Infinite Mode) \n"
   else:
       rounds_heading = f"\n{BOLD} Round {rounds_played + 1} of {num_rounds} {END}\n"

   print(rounds_heading)

   user_choice = string_checker("Choose: ", rps_list)
   print("\033[97m [#] you chose\033[0m", user_choice)


   rounds_played += 1

   if user_choice == "xxx":
       print("\033[90m [Exit Game Showing -num-rounds- ] \033[0m")
       break

        # if user are in infinite mode, incrwase number of rounds.
   if mode == "Infinite":
        num_rounds += 1

    # ramdomly choice the rps.
   comp_choice = random.choice(rps_list[:-1])

   results = rps_compare(user_choice, comp_choice)
   print()
   print(f"║[{user_choice} vs {comp_choice}, {results} ║")

print(f"num rounds: ", num_rounds)



# Game loop ends here sdewjruewoipurower29-84395832opri kewop

# Game History / Statistics area 