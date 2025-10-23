answer = input("Do you want to play a game? (Y/N)\n")
if answer.lower() != "y":
    quit()

print("You are Biscuit, a very good boy (but also a very hungry boy). 
"Your humans left a delicious sandwich on the kitchen table. "
"Can you get it without being caught?")

answer = input(                                         # STEP 1
    "You\'re on the couch. Your human is watching TV."
    "Choice A: Slowly slide off the couch (sneaky!)"
    "Choice B: Jump off dramatically (bold move!)"
    "(A/B)"
    )
if answer.lower == "a":
    print("Success! You're on the floor unnoticed.")
    answer = "2"
elif answer.lower == "b":
    print('Your human looks at you. "Biscuit?"'
      "You need to act innocent!")
    answer = "1B"
else:
    print("You can only choose between A and B - you lost the game!")
    quit()

while True:
    match answer:

        case "1B":                                       # STEP 1B
            answer = input(
                "Your human is staring at you suspiciously."
                "Choice A: Wag your tail and look cute"
                "Choice B: Pretend you're going to your water bowl"
                "(A/B)"
            )
            if answer.lower == "a":
                print('"Aww, such a good boy." Crisis averted! ')
                answer = "2"
            elif answer.lower == "b":
                answer = "2"
                print("Human relaxes and looks back at TV. Nice!")
            else:
                print("You can only choose between A and B - you lost the game!")
                quit()


        case "2":                                       # STEP 2
            answer = input(
                "You reach the doorway. The kitchen is so close!"
                "Choice A: Army crawl across the floor"
                "Choice B: Tiptoe quickly when human isn't looking"
                "(A/B)"
            )
            if answer.lower == "a":
                print('Too slow! Human turns around. "What are you up to?"')
                answer = "2B"
            elif answer.lower == "b":
                answer = "3"
                print("Perfect timing! You're in the kitchen!")
            else:
                print("You can only choose between A and B - you lost the game!")
                quit()


        case "2B":                                      # STEP 2B
            answer = input(
                '"Biscuit, come here!" Uh oh.'
                "Choice A: Obey and go back (play the long game)"
                "Choice B: Make a run for it!'"
                "(A/B)"
            )

            if answer.lower == "a":
                print('You go back. Human pets you. "Good boy."' 
                        'They go to the bathroom!')
                answer = "3"
            elif answer.lower == "b":
                print("You run! *SLIIIIIDE* You slip on the tiles!" 
                "→ GAME OVER. Humans rush over worried. No heist today.")
                quit()
            else:
                print("You can only choose between A and B - you lost the game!")
                quit()
    



        




   
