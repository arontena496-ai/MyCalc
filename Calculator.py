import os
 
 
def adddata(data1, data2):
    sum = data1 + data2
 
    return sum
 
def subdata(data1, data2):
    diff = data1 - data2
 
    return diff
 
def muldata(data1, data2):
    diff = data1 * data2
 
    return diff
 
def divdata(data1, data2):
    diff = data1 / data2
 
    return diff
 
def checkSpaces(targetStr):
    targetstr = targetStr.replace(" ", "")
    if("+" in targetStr):
        targetStr = targetStr.replace("+", " + ")
    if("-" in targetStr):
        targetStr = targetStr.replace("-", " - ")
    if("*" in targetStr):
        targetStr = targetStr.replace("*", " * ")
    if("/" in targetStr):
        targetStr = targetStr.replace("/", " / ")
 
    return targetStr
 
def mainfunc(targetData):
    resRet = 0
    prevdata = 0
 
    tmpsign = ""
    filteredData = checkSpaces(targetData)
    DataArr = filteredData.split(" ")
   
    idx = 0
    previdx = 0
    cntdel = 0
    tmpDataArr = DataArr.copy()
 
    if("*" in DataArr) or ("//" in DataArr):
        for dataT in DataArr:
            if(dataT != ""):
                if tmpsign == "*":
                    cntdel = 0
                    resRet = muldata(int(prevdata), int(dataT))
                    tmpsign = ""
                    prevdata = resRet
                    for i in range(idx, idx - (previdx + 1), -1):
                        if((previdx) == i):
                            tmpDataArr[i] = resRet
                            break
                        tmpDataArr.pop(i)
                        cntdel = cntdel + 1
                    idx = idx - (cntdel - 1)
                    continue
                elif tmpsign == "/":
                    cntdel = 0
                    resRet = divdata(int(prevdata), int(dataT))
                    tmpsign = ""
                    prevdata = resRet
                    for i in range(idx, idx - (previdx + 1), -1):
                        if((previdx) == i):
                            tmpDataArr[i] = resRet
                            break
                        tmpDataArr.pop(i)
                        cntdel = cntdel + 1
                    idx = idx - (cntdel - 1)
                    continue
 
                if(dataT.isnumeric() == False):
                    tmpsign = dataT
                else:
                    prevdata = dataT
                    previdx = idx
            idx = idx + 1
 
    DataArr = tmpDataArr
 
    for dataT in DataArr:
        if(dataT != ""):
            if tmpsign == "+":
                resRet = adddata(int(prevdata), int(dataT))
                tmpsign = ""
                prevdata = resRet
                continue
            elif tmpsign == "-":
                resRet = subdata(int(prevdata), int(dataT))
                tmpsign = ""
                prevdata = resRet
                continue
 
            if(dataT.isnumeric() == False):
                tmpsign = dataT 
            else:
                prevdata = dataT
 
    return resRet
 
sum = 0
diff = 0
prod = 0
quot = 0
 
userdata = input("Enter your process : ")
answer = mainfunc(userdata)
 
print("Final Answer is : ", answer)
 