"""
Filename: text-based_adventure_game.py
Author: <Fredys Carcamo>
Created: <DATE>
Instructor: Holtslander
Description:
    <DESCRIPTION OF THE PROGRAM>
Dependencies: parser
"""

# Import statements
from parser import Parser

# This is a dictionary
# It is a place to store variables you want to use in your story Instead of having to create and manage many different
# variables, we can just store and quickly access them here.
# Inserting a new entry: player_vars["key"] = "value"
# If you want to store a user generated value: player_vars["player"] = input("Please type your name")
# "key" is your variable name and "value" is what you are storing. (It can also be an integer. Just remove the quotes.)
#
# Accessing an entry: player_vars["key"]
# e.g.
# print(player_vars["key"])
#
# You can also overwrite an entry by just assigning a new value e.g.: player_vars["key"] = "value2"
player_vars = {
    "player" : "Henry"
}

# This is the entry point for the program. It the program should start and stop here.
# For now, all your code should be in the main function
def main():
    """
    The entry point and driver of the narrative game program.
    :return: None
    """

    # This creates a new parser object. You can use it to print your text files
    # parser.dprint("example.txt", player_vars, pause=0.1)
    # The dict and pause arguments can be omitted if you do not want a delay and do not want to format the output.
    parser = Parser()

    # Your code goes under this line.
    parser.dprint("start.txt")
    parser.dprint("choice1.txt")
    c1 = input()
    if c1 == "2":
        parser.dprint("c1left.txt")
        parser.dprint("choice2.txt")
        c2 = input()
        if c2 == "1":
            parser.dprint("c2Hide.txt")
            parser.dprint("choice3.txt")
            c3 = input()
            if c3 == "1":
                parser.dprint("c3RunOverIt.txt")
            else:
                if c3 == "2":
                    parser.dprint("c3NotRunOverIt.txt")
        else:
            if c2 == "2":
                parser.dprint("c2ConfrontIt.txt")

    else:
        if c1 == "1":
            parser.dprint("c1right.txt")
            parser.dprint("choice4.txt")
            c4 = input()
            if c4 == "1":
                parser.dprint("c4TryingToOpenTheDoor.txt")
            else:
                if c4 == "2":
                    parser.dprint("c4GoDeepIntoTheMansion.txt")
                    parser.dprint("choice5.txt")
                    c5 = input()
                    if c5 == "1":
                        parser.dprint("c5righthall.txt")
                        parser.dprint("choice6.txt")
                        c6 = input()
                        if c6 == "1":
                            parser.dprint("c6TakeTheKey.txt")
                        else:
                            if c6 == "2":
                                parser.dprint("c6NotTakeTheKey.txt")
                    elif c5 == "2":
                            parser.dprint("c5lefthall.txt")
                            parser.dprint("choice7.txt")
                            c7 = input()
                            if c7 == "1":
                                parser.dprint("c7TakeTheKey.txt")
                                parser.dprint("choice8.txt")
                                c8 = input()
                                if c8 == "1":
                                    parser.dprint("c8lefthall.txt")
                                    parser.dprint("choice9.txt")
                                    c9 = input()
                                    if c9 == "1":
                                        parser.dprint("c9KeepExploring.txt")
                                        parser.dprint("choice10.txt")
                                        c10 = input()
                                        if c10 == "1":
                                            parser.dprint("c10KeepExploringAround.txt")
                                        else:
                                            if c10 == "2":
                                                parser.dprint("c10openIt.txt")
                                                parser.dprint("choice11.txt")
                                                c11 = input()
                                                if c11 == "1":
                                                    parser.dprint("c11RUN.txt")
                                                else:
                                                    if c11 == "2":
                                                        parser.dprint("c11FightBack.txt")
                                                        parser.dprint("choice12.txt")
                                                        c12 = input()
                                                        if c12 == "1":
                                                            parser.dprint("c12KeepQuietAboutIt.txt")
                                                        else:
                                                            if c12 == "2":
                                                                parser.dprint("c12TellThePoliceAboutIt.txt")
                                    else:
                                        if c9 == "2":
                                            parser.dprint("c9GoToEntranceHall.txt")
                                            parser.dprint("choice13.txt")
                                            c13 = input()
                                            if c13 == "1":
                                                parser.dprint("c13TryGettingOutOfTheMansion.txt")
                                            else:
                                                if c13 == "2":
                                                    parser.dprint("c13GoBackUpstairs.txt")
                                else:
                                    if c8 == "2":
                                        parser.dprint("c8righthall.txt")
                                        parser.dprint("choice14.txt")
                                        c14 = input()
                                        if c14 == "1":
                                            parser.dprint("c14leavetheroom.txt")
                                        else:
                                            if c14 == "2":
                                                parser.dprint("c14stay.txt")
                            else:
                                if c7 == "2":
                                    parser.dprint("c7donttakethekey.txt")
                                    parser.dprint("choice15.txt")
                                    c15 = input()
                                    if c15 == "1":
                                        parser.dprint("c15righthall.txt")
                                    else:
                                        if c15 == "2":
                                            parser.dprint("c15lefthall.txt")
                    else:
                        if c5 == "3":
                            parser.dprint("c5Upstairs.txt")
                            parser.dprint("choice16.txt")
                            c16 = input()
                            if c16 == "1":
                                parser.dprint("c16lefthall.txt")
                            else:
                                if c16 == "2":
                                    parser.dprint("c16righthall.txt")




















    # Clean up code. Do not write any code past this line.
    parser.destroy()
    parser = None

# This tells the program to start with the main function.
if __name__ == "__main__":
    main()
