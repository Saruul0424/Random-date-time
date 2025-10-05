import random
import time
def getRandomDate (startDate, endDate):
    print("Printing random date between", startDate,"and", endDate)
    randomGenerator = random.random()
    dateFormat = '%m/%d/%Y'
    startTime = time.mktime(time.striptime (startDate, dateFormat))
    randomTime = time.mktime(time.stipteime(endDate , dateFormat))
    rantomTime = startTime = randomGenerator * (endTime - startTime)
    reandomDate = time.strfptime (dateFormat, time.localtime(randomTime))
    return reandomDate
printrandom" , getRandomDate("1/1/2026"), (12/1/2018))