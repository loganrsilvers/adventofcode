#extra functions
def colorOutput(letter):
    if letter == "r":
        # red
        return "\033[91m" + letter + "\033[0m"
    elif letter == "o":
        # yellow
        return "\033[33m" + letter + "\033[0m"
    elif letter == "y":
        # bright yellow
        return "\033[93m" + letter + "\033[0m"
    elif letter == "g":
        # green
        return "\033[92m" + letter + "\033[0m"
    elif letter == "b":
        # blue
        return "\033[94m" + letter + "\033[0m"
    elif letter == "v":
        # violet
        return "\033[95m" + letter + "\033[0m"


# roygbv

            #starting
robotpath = "r" + open("day2.txt").read()
robotpathWithAddedLetters = robotpath

allPossiblePaths = {
    "r": "oygbvr",
    "o": "ygbvro",
    "y": "gbvroy",
    "g": "bvroyg",
    "b": "vroygb",
    "v": "roygbv"
}

quantityOfNumbersInserted = 0
for i in range(0, len(robotpath)):
    currentLetter = robotpath[i]

    # if last letter is over, break 
    if (i + 1) >= len(robotpath):
        break
    letterAfter = robotpath[i + 1]

    # identify the current path to iterate 2 letterAfter based on letter
    currentStringPath = allPossiblePaths[currentLetter]
    # go into the def, and start inserting letters until letterAfter
    for j in range(0, len(currentStringPath)):
        if currentStringPath[j] != letterAfter:
            insertLetterRightHere = i + 1 + quantityOfNumbersInserted
            robotpathWithAddedLetters = (
                # from start to here
                robotpathWithAddedLetters[:insertLetterRightHere] 
                # insert the letter
                + currentStringPath[j] 
                # from letter to end
                + robotpathWithAddedLetters[insertLetterRightHere:]
            )
            # move up
            quantityOfNumbersInserted += 1
        # if letterAfter found, break 
        else:
            break


print("\n")

for i in range(0, len(robotpathWithAddedLetters)):
    currentLetter = robotpathWithAddedLetters[i]
                                    # print on same line
    print(colorOutput(currentLetter), end="")

print("\n")
print(len(robotpathWithAddedLetters) - 1)