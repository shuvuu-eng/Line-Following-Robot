from sensor import read_sensors
from movement import decide_movement

sensors, count = read_sensors()

print("Line detected by", count, "sensors")
print("Action:", decide_movement(sensors))