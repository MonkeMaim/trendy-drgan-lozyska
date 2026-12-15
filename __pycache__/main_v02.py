from RMS_Engine_Sketch_v01 import reportFlags
from CSV_Loader_v01 import readFile

# ---- 1. sciezki do plikow ----
csvPath = input("Podaj plik CSV (np. test.csv): ")
configPath = input("Podaj plik konfiguracji (np. config.txt): ")

try:
    # ---- 2. konfiguracja: 1. linia = k, 2. linia = prog ----
    with open(configPath) as f:
        k = int(f.readline())
        threshold = float(f.readline())

    # ---- 3. dane ----
    timeList, accelList = readFile(csvPath)

    # ---- 4. sprawdzenie parametrow ----
    if k <= 0:
        raise ValueError("k musi byc wieksze od 0")
    if threshold < 0:
        raise ValueError("prog nie moze byc ujemny")
    if k > len(accelList):
        raise ValueError("k jest wieksze niz liczba probek (" + str(len(accelList)) + ")")

    # ---- 5. obliczenia (kod Szymona) ----
    rsmList, flaggedList = reportFlags(csvPath, k, threshold, timeList, accelList)

    # ---- 6. raport ----
    # okno nr i obejmuje probki od i do i+k-1, wynik przypisujemy do konca okna
    print("k =", k, ", prog =", threshold)
    print("poczatek_okna  koniec_okna  RMS  flaga")
    flagCount = 0
    for i in range(len(rsmList)):
        startTime = timeList[i]
        endTime = timeList[i + k - 1]
        if flaggedList[i]:
            flag = "PRZEKROCZENIE"
            flagCount += 1
        else:
            flag = "ok"
        print(startTime, endTime, round(rsmList[i], 4), flag)

    print("Liczba okien:", len(rsmList), ", z przekroczeniem:", flagCount)

except FileNotFoundError as e:
    print("BLAD: nie znaleziono pliku", e.filename)
except ValueError as e:
    print("BLAD:", e)
