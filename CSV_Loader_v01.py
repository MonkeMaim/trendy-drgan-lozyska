def readFile(path):
    time = []
    accel = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            
            line = line.split(",", 1)
            time.append(float(line[0].strip()))
            accel.append(float(line[1].strip()))
    return time, accel