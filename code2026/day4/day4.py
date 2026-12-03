with open('data.txt') as f:
    codes = f.read().splitlines()
    longCode = "".join(codes)
    
def getPattern(code):
    minCodes = 0
    for codeLength in range(1,len(code)+1):
        codeBuffer = ['?']*codeLength
        for i in range(0,len(code)):
            codeIndex = i%codeLength
            if code[i] =='?': continue
            elif codeBuffer[codeIndex] == '?':
                codeBuffer[codeIndex] = code[i]            
            elif codeBuffer[codeIndex] != code[i]:
                #no match
                break
        else:
            #print("match:",code, codeBuffer)
            minCodes += len(codeBuffer)
            break
    return minCodes

print("For all separately:",sum(map(getPattern, codes)))
print("One long code:",getPattern(longCode))
        
    
