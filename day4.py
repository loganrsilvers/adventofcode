#fill in the ? + return the shortest repeatable sequence possible

listOfCodes = []

with open("day4.txt") as codeList:
    for line in codeList:
        listOfCodes.append(str(line.strip()))

# short codes
sequenceCounter = 0
# if only 1 letter
for i, code in enumerate(listOfCodes):
    currentCode_ListOfLetters = []   
    currentCode = code
    for letter in code:
            if letter != "?":
                currentCode_ListOfLetters.append(letter)
    if len(set(currentCode_ListOfLetters)) == 1:
       listOfCodes[i] = code.replace("?", currentCode_ListOfLetters[0])
       sequenceCounter += 1

# if only ?
for i, code in enumerate(listOfCodes):
    if len(set(code)) == 1: #if theres only 1 type of letter (its a ?)
        listOfCodes[i] = code.replace("?", "r")
        sequenceCounter += 1


listOfCodes = [code for code in listOfCodes if "?" in code]

print(listOfCodes)
print(len(listOfCodes))
print(sequenceCounter)