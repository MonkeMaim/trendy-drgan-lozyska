
def squareAccels(list):
    squaredList = []
    for i in list:
        squaredList.append(float(i) ** 2)
    return squaredList

def movingRSM(squaredList, k):
    rsmList = []
    for i in range(len(squaredList) - k + 1):
        sum = 0
        for j in range(k):
            sum += squaredList[i + j]
        rsmList.append((sum/k) ** 0.5)
    return rsmList

def flagging(rsmList, threshold):
    flaggedList = []
    for i in rsmList:
        if i > threshold:
            flaggedList.append(True)
        else:
            flaggedList.append(False)
    return flaggedList

def reportFlags(path, k, threshold, timeList, accelList):
    accelSquaredLists = squareAccels(accelList)
    rsmList = movingRSM(accelSquaredLists, k)
    flaggedList = flagging(rsmList, threshold)

    ##(być może będzie zwracane w jakiejś ładnej strukturze, np. w słowniku)
    print(f"Acceleration data from {path} with moving RSM window size {k} and threshold {threshold}:")
    print(f"Total number of RSM values: {len(rsmList)}")
    print(f"Total number of flagged values: {sum(flaggedList)}")

    for i in range(len(flaggedList)):
        if flaggedList[i]:
            print(f"Flagged at time {timeList[i]} with RSM value {rsmList[i]}")


