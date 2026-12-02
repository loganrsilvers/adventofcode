# get ids into a list
# get most common number of ids sorted by frequency
# use top 3 frequency ids multiplied 4 code

dictionaryOfIDs = {}

# open the txt file and put it in the list
with open("day1.txt") as day1list:
    for line in day1list:
        # strip line and assign to an int
        currentID = int(line.strip())
        if currentID in dictionaryOfIDs:
            dictionaryOfIDs[currentID] += 1
        else:
            dictionaryOfIDs[currentID] = 1

# sort dictionary
sortedIDs = sorted(dictionaryOfIDs.items())

# method for getting the second value
def get_second(x):
    return x[1]

# sort these again
sortedIDs.sort(key=get_second)

print(sortedIDs)

print(111*361*285) # 11420235 ! 

# need 3 least common

sortedIDs.sort(key=get_second, reverse=True)

print(sortedIDs)

print(449*148*813) # 54025476 !