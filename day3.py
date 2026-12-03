# identify squares in the map

treeCoords = []
with open("day3.txt") as treeMap:
    for eachLineNum, line in enumerate(treeMap):
        for eachRow, letter in enumerate(line.strip()):
            if letter == "#":
                treeCoords.append((eachRow, eachLineNum))

numOfSquares = 0
for tree1 in treeCoords:
    for tree2 in treeCoords:
        x1, y1 = tree1
        x2, y2 = tree2

        if y1 == y2 and x2 > x1:
            #the distance will also be the sitance down (square)
            lengthOfSquare = x2 - x1

            if (x1, y1 + lengthOfSquare) in treeCoords and (x2, y1 + lengthOfSquare) in treeCoords:
                numOfSquares += 1

print(numOfSquares)

