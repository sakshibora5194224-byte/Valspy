# avoidance.py - simple reactive avoidance using ultrasonic sensor
from ultrasonic.ultrasonic_gpiozero import get_distance
from motors.motors_gpiozero import get_robot
import time

def avoid_once():
    r = get_robot()
    d = get_distance()
    print('Distance (cm):', d)
    if d is None:
        return
    if d < 25:
        if r: r.stop()
        print('Obstacle detected - stopped')
    else:
        if r: r.forward()
        print('Path clear - moving forward')

if __name__ == '__main__':
    avoid_once()
