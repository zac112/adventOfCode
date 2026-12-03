with open('data.txt') as f:
    data = f.read()


def countSteps(data, colors):
    curColor = 'r'
    steps = []
    for index, color in enumerate(data,start=1):
        curIndex = colors.index(curColor)
        nextCol = (colors*2).index(color,curIndex+1)
        distance = nextCol-curIndex
        steps.append(distance)
        curColor = color

    print(sum(steps))

colors = 'roygbv'
countSteps(data, colors)

#furthest distance
data = list(data)
data.sort(key=lambda a:'oygbvr'[::-1].index(a))
print(data)
countSteps(data, colors)
