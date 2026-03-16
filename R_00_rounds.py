# make text bold 
BOLD = '\033[1m'
END = '\033[0m'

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


# Main Routine Starts Here 

# Intialise game varibles
mode = "REGULAR"
rounds_played = 0


print(f"{BOLD}           Rock | Paper | Scissors | GAME| {END}")
print(f"{BOLD}✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ ✂ {END}")

# Instuctions 

# Ask user for number of rounds / infinite mode 
num_rounds = int_check("\n\033[96m  [?] How many rounds would you like? Push <enter> for infinite mode: \033[0m")

# Game Loop starts here 


if num_rounds == "Infinite":
    mode = "Infinite"
    num_rounds = 5

 
# Game Loop ends here
while rounds_played < num_rounds:
   
   if mode == "Infinite":
       rounds_heading = f"\n{BOLD} Round {rounds_played +1}{END} (Infinite Mode) \n"
   else:
       rounds_heading = f"\n{BOLD} Round {rounds_played + 1} of {num_rounds} {END}\n"

   print(rounds_heading)

   user_choice = input("Choose: ")


   rounds_played += 1

   if user_choice == "xxx":
       break

        # if user are in infinite mode, incrwase number of rounds.
   if mode == "Infinite":
        num_rounds += 1


print("num rounds: ", num_rounds)



# Game loop ends here sdewjruewoipurower29-84395832opri kewop

# Game History / Statistics area 