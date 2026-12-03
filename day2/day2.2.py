def colorOutput(letter):
    if letter == "r" or letter == "6":
        # red
        return "\033[91m" + letter + "\033[0m"
    elif letter == "o" or letter == "5":
        # yellow
        return "\033[33m" + letter + "\033[0m"
    elif letter == "y" or letter == "4":
        # bright yellow
        return "\033[93m" + letter + "\033[0m"
    elif letter == "g" or letter == "3":
        # green
        return "\033[92m" + letter + "\033[0m"
    elif letter == "b" or letter == "2":
        # blue
        return "\033[94m" + letter + "\033[0m"
    elif letter == "v" or letter == "1":
        # violet
        return "\033[95m" + letter + "\033[0m"
#----------------------------------------------------------

robotPath = open("day2.txt").read()

numberpath = []

for letter in robotPath:
    if letter is "r":
        numberpath.append(6)
    elif letter is "o":
        numberpath.append(5)
    elif letter is "y":
        numberpath.append(4)
    elif letter is "g":
        numberpath.append(3)
    elif letter is "b":
        numberpath.append(2)
    elif letter is "v":
        numberpath.append(1)

numberpath.sort(reverse=True)
for number in numberpath:
    print(colorOutput(str(number)), end="")

addedEverything = 0
for eachNum in numberpath:
    addedEverything += eachNum

print(addedEverything) #4295 (too low)
