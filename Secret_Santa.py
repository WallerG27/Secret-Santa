# This is a comment
# This is for giving each person a random other person for "Secret Santa"
import random
import smtplib
from datetime import datetime
from email.message import EmailMessage

# I'm importing the email and it's password from a different file for security reasons, I don't want to share that info on github
from Email_Info import EMAIL, PASSWORD

# -*- coding: utf-8 -*-
"""
Created on Thu Nov  2 13:50:57 2023
(Wanted to Create a Secret Santa Solver)

Created on Wed Dec  6 19:09:46 2023
(Got signed up to create a Secret Santa Randomizer for the family, no more names in hats)

Created on Thu Nov  7 16:05:48 2024
(I removed some bugs, like the ability to get yourself, and separted the project because it could now email you! or you know not.)

Created on Thu Nov  13 1:11:00 2025
(Combined the projects back into one project and added a menu.)

Created on Thu Feb  5 16:08:48 2026
(Worked on adding the random messsages to the email.)

Created on Thu Feb  17 02:37:43 2026
(Finished working on the email, fixed a few bugs, polished the program, only thought about crying once, while getting ready for GitHub!)

@author: Gavin
"""

"""
To Do:
-Possibly add wait to the basic text versin so you don't have to do it yourself
-Allow you to add or open the list from the program
-Make a second menu to open the PeoplePlaying.txt file so you could add or remove someone without having to open the file yourself
-Add a way everyone can add a wish list and that is shown
-fix the randomperson function, it's a bit of a mess and I think I can make it better
"""
# Copied from 6.6 Cengage projects btw
# Ends the menu
QUIT = ""
# Holds the possible inputs
COMMANDS = ("1", "2", "3", "4", "5", "")
# Prints the possible inputs
MENU = """How do you want the results?:
1   Prints the Text
2   Emails the Text
3   Reveal All
4   Reshuffle
5   Show Who is Playing
ENTER   Quit the program"""

# Change file name here
fileName = "PeoplePlaying.txt"


def menu():
    while True:
        print("\nWelcome back to your favorite project: Secret Santa!")
        print(MENU)
        command = acceptCommand()  # Checks the input was vaild
        runCommand(command)  # After it was shown to be vaild it runs it
        if command == QUIT:  # if command was quit it, well, quits
            print("\nMerry, Soon to be, Christmas!")
            break


def runCommand(command):
    """Selects and runs a command."""
    if command == "1":
        printReveal()
    elif command == "2":
        emailReveal()
    elif command == "3":
        print("Here is who everyone has:")
        listAll("revealList.txt")
    elif command == "4":
        clearLyst()
        randomPerson(fileName)
    elif command == "5":
        print("People playing are:")
        listAll("PeoplePlaying.txt")


def acceptCommand():
    """Inputs and returns a legitimate command number."""
    while True:
        command = input("\nEnter a number: ")
        if command not in COMMANDS:
            print("Error: command not recognized")
        else:
            return command


def nameList(fileName):
    # Opens the file and reads the names
    fileOpen = open(fileName, "r")
    fileRead = fileOpen.read()
    fileOpen.close()
    wordList = fileRead.split()

    # The list for new names getting added to a list
    newName = []

    # Adds each name to a list
    for word in wordList:
        if word not in newName:
            newName.append(word)


def randomPerson(
    fileName,
):  # This needs fixed and updating, look into stuffle from random
    # opens and reads the file
    lines, tLines = readFile(fileName)

    # so the loop doesn't blow up
    lineNum = 1
    usedNum = []

    # Loop for the random numbers
    while (tLines + 1) != lineNum:
        # Random person/number
        randomNum = random.randint(1, tLines)

        # Doubles checks the random number isn't themselves
        while randomNum == lineNum:
            randomNum = random.randint(1, tLines)

        # Checked the number hasn't been used yet
        while randomNum in usedNum:
            randomNum = random.randint(1, tLines)
            if randomNum == lineNum:
                randomNum = random.randint(
                    1, tLines
                )  # Looking back this is super dumb and I need to fix this
        # Fixed last person getting themselves
        if randomNum == tLines:
            if lineNum == tLines:
                randomPerson(fileName)

        # After all the checks adds the new number to the list
        usedNum.append(randomNum)

        # Helps with the formating of the results
        gifter = lines[lineNum - 1]
        gifter = gifter[:-1]
        giftGetter = lines[randomNum - 1]
        giftGetter = giftGetter[:-1]

        # Prints the results
        lyst = str((gifter) + " has " + (giftGetter))

        outFile = open("revealList.txt", "a")
        newLyst = (lyst) + "\n"
        outFile.write(newLyst)
        outFile.close()
        lineNum += 1


def clearLyst():
    # opens the file and sets it to blank text
    outFile = open("revealList.txt", "w")
    outFile.write("")
    outFile.close()


def emailReveal():
    # Get the current date and time and grab the year
    current_datetime = datetime.now()
    current_year = current_datetime.year

    # user input
    endFile = "revealList.txt"
    file = "PeoplePlaying.txt"

    # opens and reads the file
    lines, tLines = readFile(endFile)

    # Reads file to display names and numbers
    openFLines = open(file, "r")
    fLines = openFLines.readlines()

    # so the loop doesn't blow up
    lineNum = ""

    # loop
    while True:
        # Display list
        print("Secret Santa List:")
        for i, name in enumerate(fLines, start=1):
            print(f"{i} : {name.strip()}")

        # Get input
        lineNum = input("Enter Your Number: ").strip()

        # Check if user pressed Enter or wants to quit
        if lineNum == QUIT or lineNum == "":
            return  # back to menu

        # Convert to int safely
        try:
            lineNum = int(lineNum)
        except ValueError:
            print("\nPlease enter a valid number!")
            continue

        if lineNum < 1 or lineNum > tLines:
            print("\nInvalid Number")
            continue

        randMessage = randomMessage()

        # Working
        message = (
            str(lines[lineNum - 1])
            + "Good luck, have fun, and start the brain storming! *I don't know what else to put here -._('-')_.-\n"
            + randMessage
        )

        receiver_email = input("Please Type Your Email:   ")
        if not receiver_email:
            print("\nEmail cannot be empty")
            continue

        subject = "Secret Santa for " + str(current_year)

        msg = EmailMessage()
        msg["From"] = EMAIL
        msg["To"] = receiver_email
        msg["Subject"] = subject
        msg.set_content(message)

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(EMAIL, PASSWORD)
        server.send_message(msg)
        server.quit()

        print("""Email should have been sent
        ***Double Check your junk mail!***
              """)


def printReveal():
    # user input
    endFile = "revealList.txt"

    # opens and reads the file
    lines, tLines = readFile(endFile)

    # so the loop doesn't blow up
    LineNum = ""

    # loop
    while LineNum != 0:
        # input
        print("Secret Santa List:")

        LineNum = input("Enter Your Number:")
        if LineNum == QUIT:
            break
        LineNum = int(LineNum)

        # Error
        if LineNum > tLines:
            print("\n\n\n\n\n\n\n\n\n\n")
            print(randomMessage())
        # Working
        elif LineNum > 0:
            print(LineNum, ":", lines[LineNum - 1])
            print(">>>Type A Number Greater Than", tLines)


def randomMessage():
    messageFile = "ChristmasMessages.txt"
    lines, tLines = readFile(messageFile)
    return random.choice(lines)


def listAll(file):
    # opens and reads the file
    lines, tLines = readFile(file)

    LineNum = 0
    while LineNum != tLines:
        print(lines[LineNum])
        LineNum += 1


def shuffle():
    clearLyst()  # Clears the list which holds the given resolutes
    nameList(fileName)  # Creates a list with each name
    randomPerson(
        fileName
    )  # Uses the list of names and shuffles it into random posistons


def readFile(file):
    # opens and reads the file
    with open(file, "r", encoding="utf-8") as f:
        lines = f.readlines()
    totalLines = len(lines)

    return lines, totalLines


# input
def main():
    menu()  # Opens the menu which will ask how to show the results


if __name__ == "__main__":
    main()
