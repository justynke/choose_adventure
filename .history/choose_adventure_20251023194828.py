answer = input("Do you want to play a game? (Y/N)\n")
if answer.lower() != "y":
    quit()

print ("You are Biscuit, a very good boy (but also a very hungry boy). Your humans left a delicious sandwich on the kitchen table. Can you get it without being caught?")

answer = input(                                         # STEP 1
    "You\'re on the couch. Your human is watching TV. \nChoice A: Slowly slide off the couch (sneaky!) \nChoice B: Jump off dramatically (bold move!) \n(A/B)\n"
    )
if answer.lower() == "a":
    print("Success! You're on the floor unnoticed.")
    answer = "2"
elif answer.lower() == "b":
    print('Your human looks at you."Biscuit?" You need to act innocent!')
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
            if answer.lower() == "a":
                print('"Aww, such a good boy." Crisis averted! ')
                answer = "2"
            elif answer.lower() == "b":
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
            if answer.lower() == "a":
                print('Too slow! Human turns around. "What are you up to?"')
                answer = "2B"
            elif answer.lower() == "b":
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

            if answer.lower() == "a":
                print('You go back. Human pets you. "Good boy."' 
                        'They go to the bathroom!')
                answer = "3"
            elif answer.lower() == "b":
                print("You run! *SLIIIIIDE* You slip on the tiles!" 
                "→ GAME OVER. Humans rush over worried. No heist today.")
                quit()
            else:
                print("You can only choose between A and B - you lost the game!")
                quit()

        case "3":                                           # STEP 3
            
            answer = input(
                "You're in! But those tiles are slippery."
                "Choice A: Walk on the rug (quiet but slow)"
                "Choice B: Risk the tiles (fast but noisy)"
                "(A/B)"
            )

            if answer.lower() == "a":
                print("Smart! No sound.")
                answer = "4"
            elif answer.lower() == "b":
                answer = "3B"
                print('*CLICK CLICK CLICK* "Biscuit?" You hear from the other room.')
            else:
                print("You can only choose between A and B - you lost the game!")
                quit()


        case "3B":

            answer = input(
                "Your human calls out but hasn't come in yet."
                "Choice A: Freeze and hide behind the trash can"
                "Choice B: Quickly lie down and pretend to sleep"
                "(A/B)"
            )

            if answer.lower() == "a":
                print('"Must be nothing." Success!')
                answer = "4"
            elif answer.lower() == "b":
                print("They come in. \"Why are you sleeping HERE?\" They're confused" 
                "but carry you back to the couch. → GAME OVER")
                quit()
            else:
                print("You can only choose between A and B - you lost the game!")
                quit()

        case "4":

            answer = input(
                "Time to climb! The sandwich is so close."
                "Choice A: Jump onto the chair directly"
                "Choice B: Push the chair closer first (smart!)"
                "(A/B)"
            )

            if answer.lower() == "a":
                print("You jump but miss! *THUD* You're okay but...")
                answer = "4B"
            elif answer.lower() == "b":
                print("Genius! Chair positioned perfectly.")
                answer = "5"
            else:
                print("You can only choose between A and B - you lost the game!")
                quit()

        case "4B":

            answer = input(
                "That was loud! And you're still on the floor."
                "Choice A: Try jumping again (quickly!)"
                "Choice B: Use your paw to pull the sandwich off the table"
                "(A/B)"
            )


            if answer.lower() == "a":
                print("Made it! You're on the chair! But you hear footsteps... ")
                answer = "5B"
            elif answer.lower() == "b":
                print("*CRASH!* The plate falls! The sandwich lands on the floor" 
                    "but so does the plate! Too noisy! → GAME OVER")
                quit()
            else:
                print("You can only choose between A and B - you lost the game!")
                quit()


        case "5":

            answer = input(
                "You're on the chair! Victory is near!"
                "Choice A: Grab the whole sandwich and run"
                "Choice B: Take just one bite (sneaky)"
                "(A/B)"
            )

            if answer.lower() == "a":
                print("Made it! You're on the chair! But you hear footsteps... ")
                answer = "5B"
            elif answer.lower() == "b":
                print("You got it! You jump down and run to your bed!"
                "You hear \"BISCUIT!!\" but you're already munching. → VICTORY!")
                break
            else:
                print("You can only choose between A and B - you lost the game!")
                quit()


        case "5B":
        
            answer = input (
                "You made it but someone's coming!"
                "Choice A: Grab sandwich and bail NOW"
                "Choice B: Hide under the table"
                "(A/B)"
            )

            if answer.lower() == "a":
                print("You grab it and jump! Human sees you mid-air with the sandwich!"
                    '"BISCUIT NO!" But too late! → VICTORY (but you\'re in trouble)')
                break
            elif answer.lower() == "b":
                print("You hide. They walk past to the fridge. When they leave...")
                answer = "5"
            else:
                print("You can only choose between A and B - you lost the game!")
                quit()
        

print("Thank you for your time and thanks for supporting Biscuit on his way to the sandwich - you did it right! :)")

