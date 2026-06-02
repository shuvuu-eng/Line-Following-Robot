def decide_movement(sensor):
   
    if len(sensor) < 6:
        sensor = sensor + [0] * (6 - len(sensor))
    else:
        sensor = sensor[:6]

    if all(v == 0 for v in sensor):
        return "Stop Robot"
        
    elif all(v == 1 for v in sensor):
        return "Junction Detected"
        
    elif sensor[2] == 1 or sensor[3] == 1:
        return "Move Forward"
        
    elif sensor[0] == 1 or sensor[1] == 1:
        return "Turn Left"
        
    elif sensor[4] == 1 or sensor[5] == 1:
        return "Turn Right"