forest = set()
with open('data.txt') as f:
    data = f.readlines()

#print(data)
    
for y,line in enumerate(data):
    for x,character in enumerate(line):
        if character == "#":
            forest.add((x,y))

print(len(forest))
squares = 0

for startCol in range(len(data[0])):
    colVals = list(filter(lambda a:a[0]==startCol, forest))
    colVals.sort(key=lambda a:a[1])
    for x,topLeft in enumerate(colVals):
        for bottomLeft in colVals[x+1:]:
            distance = bottomLeft[1]-topLeft[1]
            if (topLeft[0]+distance,topLeft[1]) in forest and \
                (bottomLeft[0]+distance,bottomLeft[1]) in forest:
                squares += 1

print(squares)

tuplesum = lambda a,b:(a[0]+b[0],a[1]+b[1])
getDir = lambda a,b:(b[0]-a[0],b[1]-a[1])

squares = []
for tree in forest:
    for otherTree in forest:
        if tree == otherTree: continue
        if otherTree[0] <= tree[0]: continue
        if otherTree[1] > tree[1]: continue
        
        direction = getDir(tree,otherTree)
        directionToOtherCorner = (direction[1], -direction[0])
        secondCorner = tuplesum(tree,directionToOtherCorner)
        if secondCorner not in forest: continue
        
        lastCorner = tuplesum(secondCorner,direction)
        if lastCorner not in forest: continue

        squares.append((tree, otherTree, secondCorner, lastCorner))

#print(squares)
print(len(squares))
