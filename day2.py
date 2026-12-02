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

robotpath = open("day2.txt").read()

allPossiblePaths = {
    "r": "roygbv",
    "o": "oygbvr",
    "y": "ygbvro",
    "g": "gvroby",
    "b": "bvrogy",
    "v": "vrogyb"
}


numOfSteps = 0

for i in range(0, len(robotpath)):
    currentLetter = robotpath[i]
    print(colorOutput(currentLetter))
    print(currentLetter)
    if i + 1 < len(robotpath):
        letterAfter = robotpath[i + 1]
    else:
        break

    currentStringPath = allPossiblePaths[currentLetter]
    for j in range(0, len(currentStringPath)):
        if currentStringPath[j] == letterAfter:
            break
        else:
            numOfSteps += 1
            continue

print(numOfSteps)