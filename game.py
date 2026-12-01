import random
print("THE HAUNTED MANSION")
print("You wake up on the front porch of an old, scary and haunted mansion")
print("You step inside the mansion...")
print("Bang! the doors of the mansion close behind you")
name = input("What Is Your Name?" )
print("Welcome,", name, "to the Haunted Mansion")
print("You see 2 doors...")
print("Where are you going?")
print("Option 1: The Library")
print("Option 2: The Basement")
choice = input("choose either option 1 or option 2" )
survived = False

if choice == "1":
    print("You have decided to enter the Gloomy Library!\n")
    print("A library is a vast place where people learn, explore and discover new things through reading. However, this place is not just any normal library... Hidden in the depths of this mysterious library, there resides a murderous ghost, known to trick his victims into causing their own death. Nobody knows how many people have fallen victim to his evil tricks, but one thing is certain; once you enter, escape is not guaranteed...\n")
    print("Eager to escape, you walk deeper into the library.")
    print("You discover 7 mysterious books on the shelf.")
    print("Select the correct book to reveal a trapdoor.\n")
    print("Book 1: Dracula by Bram Stoker")
    print("Book 2: The Haunting of Hill House by Shirley Jackson")
    print("Book 3: The Exorcist by William Blatty")
    print("Book 4: IT by Stephen King")
    print("Book 5: The Shining by Stephen King")
    print("Book 6: Frankenstein by Mary Shelley")
    print("Book 7: Rosemary's Baby by Ira Levin")
    print("\nA mysterious piece of paper lies on the table...")
    print("It reads:\nI am the ghost who haunts this library,\nMy story is hidden in a book about a haunted hotel.\nEscape, or DIE!\n")

    book = input("Which book will you investigate? Choose 1, 2, 3, 4, 5, 6, or 7: ")

    
    if book == "5":
        print("\nCorrect! You discovered the ghost's story!\nA secret trapdoor opens beneath your feet.\nYou climb down into the darkness.")
        print("\nTHE UNDERGROUND PASSAGE\nYou discover a locked security door.\nA three digit code is required to escape.\nYou notice three objects nearby.")
        print("\nOBJECT 1: AN OLD CLOCK\nThe clock is frozen at exactly 9 o'clock.")
        print("\nOBJECT 2: A PHOTOGRAPH\nYou turn the photograph over.\nSomeone has written the number 7 on its back.")
        print("\nOBJECT 3: AN OLD DIARY\nYou open the diary.\nThe number 3 is circled on the final page.\nFind the correct code in the correct order to progress.")

        attempts = 2

        while attempts > 0:
            code = input("Enter the three digit security code: ")

            if code == "739":
                print("\nCORRECT! The security door unlocks.")
                print("You enter the ghost's chamber.")
                break
            else:
                attempts = attempts - 1
                if attempts > 0:
                    print("\nINCORRECT CODE! You have one attempt remaining.")
                else:
                    print("\nINCORRECT CODE!")
                    print("The security door gets locked forever.\nYou cannot escape!\nThe ghost catches you!\nGAME OVER!")

        if code == "739":
            print("\nROOM 3: THE GHOST'S CHAMBER\nThe murderous ghost appears before you!\nIt gives you one final challenge.")
            print("\nFINAL RIDDLE:\nThe more of me there is,\n the less you see of me.\nWhat am I?")

            answer = input("Enter your answer: ").lower()

            if answer == "darkness":
                print("\nCORRECT! The ghost screams in defeat!")
                print("A secret exit opens behind you.")
                print("You have escaped the underground passage!")
                survived = True
            else:
                print("\nINCORRECT!")
                print("The ghost grabs you from the darkness!")
                print("GAME OVER!")

        else:
            print("\nINCORRECT CODE!")
            print("The security door gets locked forever.\nYou cannot escape!\nThe ghost catches you!\nGAME OVER!")

    else:
        print("\nINCORRECT!\nA heartwrenching scream shakes the library.\nThe murderous ghost appears behind you!\nYOU HAVE BEEN CAUGHT!\nGAME OVER!")


elif choice == "2":
    print("You have decided to enter the Dark Basement!\nROOM 1: THE STORAGE ROOM\nYou find a mysterious spinning wheel.\n1. Solve the security code")
    print("2. Spin normally")
    choice2 = input("Choose 1 or 2: ")

    if choice2 == "1":
        print("\nTHE SECURITY CODE:\nFind the three digit number between 100 and 200.\nIt is divisible by both 7 and 9.")
        puzzle = input("Enter the code: ")

        if puzzle == "126":
            chance = 50
            attempts = 2
            print("CORRECT! Your chances have increased!")
        else:
            chance = 33
            attempts = 1
            print("Incorrect! You must use the normal odds.")
    else:
        chance = 33
        attempts = 1

    escaped = False
    used = 0

    while used < attempts and escaped == False:
        spin = input("\nType spin to spin the wheel: ").lower()

        if spin == "spin":
            used = used + 1
            result = random.randint(1, 100)
            print("The wheel spins...")

            if result <= chance:
                print("RESULT: YES!")
                print("You found a torch!")
                escaped = True
            else:
                print("RESULT: NO!")

    if escaped:
        print("\nTHE TRAP ROOM\nThe floor begins to collapse!\nAnother uncanny spinning wheel appears.\n1. Solve the security code\n2. Spin normally")
        choice2 = input("Choose 1 or 2: ")

        if choice2 == "1":
            print("\nTHE SECURITY CODE:\nFind a three digit number between 300 and 400.\nIt is divisible by both 8 and 9.")
            puzzle = input("Enter the code: ")

            if puzzle == "360":
                chance = 60
                attempts = 2
                print("CORRECT! Your chances have increased!")
            else:
                chance = 15
                attempts = 5
                print("Incorrect! You must use the normal odds.")
        else:
            chance = 15
            attempts = 5

        escaped = False
        used = 0

        while used < attempts and escaped == False:
            spin = input("\nType spin to spin the wheel: ").lower()

            if spin == "spin":
                used = used + 1
                result = random.randint(1, 100)
                print("The wheel spins...")

                if result <= chance:
                    print("RESULT: YES!")
                    print("You jump across the collapsing floor!")
                    escaped = True
                else:
                    print("RESULT: NO!")

        if escaped:
            # ROOM 3: THE THREE DOORS
            print("\nROOM 3: THE THREE DOORS\nThree mysterious doors stand before you.\nOnly one leads to the exit.\n1. Solve the final security code\n2. Spin normally")
            choice2 = input("Choose 1 or 2: ")

            if choice2 == "1":
                print("\nTHE FINAL SECURITY CODE:\nFind the three digit number between 500 and 600.\nIt is divisible by both 7 and 13.\nIts digits add up to 15.")
                puzzle = input("Enter the code: ")

                if puzzle == "546":
                    chance = 70
                    attempts = 2
                    print("CORRECT! Your chances have increased!")
                else:
                    chance = 5
                    attempts = 10
                    print("Incorrect! You must use the normal odds.")
            else:
                chance = 5
                attempts = 10

            escaped = False
            used = 0

            while used < attempts and escaped == False:
                spin = input("\nType spin to spin the wheel: ").lower()

                if spin == "spin":
                    used = used + 1
                    result = random.randint(1, 100)
                    print("The wheel spins...")

                    if result <= chance:
                        print("RESULT: YES!")
                        print("You opened the correct door!")
                        escaped = True
                    else:
                        print("RESULT: NO!")

            if escaped:
                print("\nYou discover a golden key\nYou unlock the basement exit!\nYou have escaped the basement!")
                survived = True
            else:
                print("\nYou ran out of attempts!\nThe doors lock forever!\nGAME OVER!")
        else:
            print("\nYou ran out of attempts!\nThe floor collapses!\nGAME OVER!")
    else:
        print("\nYou ran out of attempts!\nThe monster catches you!\nGAME OVER!")

if survived:
    print("\nYou enter a final hall...\nBut this isn't just any normal hall, it is filled with skulls, skeletons and bones of dead people!\nA terrifying monster stands before you.\nIt looks directly at you...")
    print("My name is BONECRUSHER, I have murdered my victims and used their bones as decorations in my haunted mansion.\n Not many have made it this far, so I congratulate you.\nBut will you be able to escape my wrath?\nBONECRUSHER: Choose your weapon carefully\n1. Fire\n2. Electricity\n3. Ice\n4. Earth")

    weapon = input("Which weapon will you choose? ").lower()

    if weapon == "1" or "fire" in weapon:
        damage = 30
        print("You received a FLAMING SWORD!")
    elif weapon == "2" or "electricity" in weapon:
        damage = 40
        print("You received a LIGHTNING STAFF!")
    elif weapon == "3" or "ice" in weapon:
        damage = 20
        print("You received an ICE DAGGER!")
    elif weapon == "4" or "earth" in weapon:
        damage = 15
        print("You received a EARTH SCYTHE!")
    else:
        damage = 5
        print("You received a basic WOODEN STICK!")

    bonecrusher = 100
    player = 100
    weapon_attacks = 0
    frozen = False
    shocked = False

    print("\nTHE BATTLE BEGINS!")

    while bonecrusher > 0 and player > 0:
        print("\nBonecrusher Health:", bonecrusher)
        print("Your Health:", player)
        print("1. Attack\n2. Dodge")

        action = input("What will you do? ")
        boss_can_attack = True

        if action == "1":
            weapon_attacks = weapon_attacks + 1
            bonecrusher = bonecrusher - damage

            print("You attacked Bonecrusher!")
            print("You dealt", damage, "damage!")

            if weapon == "1" or "fire" in weapon:
                if weapon_attacks % 3 == 0:
                    bonecrusher = bonecrusher - 20
                    print("\nFIRE POWER-UP! Bonecrusher is burning!\nExtra 20 damage!")

            elif weapon == "2" or "electricity" in weapon:
                if random.randint(1, 100) <= 25:
                    shocked = True
                    print("\nELECTRIC POWER-UP! Bonecrusher is stunned!")

            elif weapon == "3" or "ice" in weapon:
                if weapon_attacks % 3 == 0:
                    frozen = True
                    print("\nICE POWER-UP! Bonecrusher has been frozen!")

            elif weapon == "4" or "earth" in weapon:
                if weapon_attacks % 2 == 0:
                    player = min(player + 20, 100)
                    print("\nEARTH POWER-UP! You recovered 20 health!")

        elif action == "2":
            if random.randint(1, 100) <= 60:
                print("SUCCESSFUL DODGE! You avoided Bonecrusher's attack!")
                boss_can_attack = False
            else:
                print("FAILED DODGE! Bonecrusher caught you!")

        else:
            print("Invalid choice! You lost your chance to attack.")

        if bonecrusher > 0 and boss_can_attack:
            if frozen:
                print("Bonecrusher is frozen and cannot attack!")
                frozen = False
            elif shocked:
                print("Bonecrusher is stunned and cannot attack!")
                shocked = False
            else:
                player = player - 20
                print("Bonecrusher has attacked you!")
                print("You lost 20 health!")

    if bonecrusher <= 0:
        print("\nBONECRUSHER HAS FINALLY BEEN DEFEATED!\nHis bones fall to the ground.\nThe mansion doors open with an eerie creak...\nYou run outside and escape!\nCONGRATULATIONS", name, "! YOU WIN!")

    else:
        print("\nBONECRUSHER has defeated you!\nGAME OVER!")