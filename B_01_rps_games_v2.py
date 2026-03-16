import sys, os, random, time 
 
for i in range(11):
    b = '█'*i + '░'*(10-i)
    print(f'\rProgress: [{b}] {i*10}%', end=''); time.sleep(0.1)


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
        rounds_result = "tie"

    elif user == "paper" and comp == "rock":
        rounds_result = "win"
    elif user == "scissors" and comp == "paper":
        rounds_result = "win"
    elif user == "rock" and comp == "scissors":
        rounds_result = "win"


    # if its
    else:
        rounds_result = "lose"

    return rounds_result
#----------------------------------------------------------------

# Main Routine Starts Here 

# Intialise game varibles
mode = "\033[90m REGULAR\033[0m"
rounds_played = 0
rounds_tied = 0
rounds_lost = 0


rps_list = ["rock", "paper", "scissors", "xxx"]
game_history = []


print(f"{BOLD}           Rock | Paper | Scissors | GAME| {END}")
for c in f"{BOLD}✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ {END}": sys.stdout.write(c); sys.stdout.flush(); time.sleep(0.05)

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
num_rounds = int_check(f"\n\033[96m\n{BOLD} [?] How many rounds would you like? Push <enter> for infinite mode: {END}\033[0m")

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

       # ramdomly choice the rps.
   comp_choice = random.choice(rps_list[:-1])


   if user_choice == "xxx":
       print("\033[90m [Exit Game Showing -num-rounds- ] \033[0m")
       break
   
   rounds_played += 1

        # if user are in infinite mode, incrwase number of rounds.
   if mode == "Infinite":
        num_rounds += 1


   results = rps_compare(user_choice, comp_choice)

   # Adjust game lost / game tied connters and add results to game history.
   if results == "tie":
       rounds_tied += 1 
       feedback = "It's a tie!"
   elif results == "lose":
       rounds_lost += 1
       feedback = "You lose"
   else :
       feedback = "You won"

       
   print()
   round_feedback = f" {user_choice} vs {comp_choice}, {feedback} \t"
   history_item = f" Rounds: {rounds_played} - {round_feedback} \t"

   print(round_feedback)
   game_history.append(history_item)

if rounds_played > 0:

    # Game History / Statistics area 
    rounds_won = rounds_played - rounds_tied - rounds_lost
    percent_won = rounds_won / rounds_played * 100
    percent_lost = rounds_lost / rounds_played * 100
    percent_tied = 100 - percent_won - percent_lost

    print("--- Game Statistics---")
    print(f"o Won: {percent_won:.2f}\t")
    print(f"o Lost: {percent_lost:.2f}\t")
    print(f"o Tied: {rounds_tied:.2f}")

        #Game History
    see_history = string_checker(f"\n\033[96m{BOLD}\n[?] Do you wnat to see your Game History? {END}\033[0m")
    if see_history == "yes":
        for item in game_history:
            print(item)

    print()
    print("Thanks for playing R.P.S.")

else: 
    print("Your are Bhavneet")
