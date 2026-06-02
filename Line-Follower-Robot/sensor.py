def read_sensors():
    sensors = list(map(int, input("Enter 6 sensor values: ").split()))
    count = len(list(filter(lambda x: x == 1, sensors)))
    return sensors, count

