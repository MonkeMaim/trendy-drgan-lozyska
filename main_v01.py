import time
time0 = time.time()

from RMS_Engine_Sketch_v01 import reportFlags

from CSV_Loader_v01 import readFile 

timeList, accelList = readFile("test.csv")
reportFlags("test.csv", 5, 2.2, timeList, accelList)

time1 = time.time()
print(f"Execution time: {time1 - time0} seconds")