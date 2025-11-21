# motors_gpiozero.py - uses gpiozero Robot for differential drive
try:
    from gpiozero import Robot
except Exception as e:
    Robot = None
    print('gpiozero not available:', e)

# default pins (update to your wiring in docs)
LEFT_PINS = (17,18)
RIGHT_PINS = (22,23)

def get_robot():
    if Robot is None:
        return None
    return Robot(left=LEFT_PINS, right=RIGHT_PINS)

if __name__ == '__main__':
    r = get_robot()
    if r:
        print('Testing motors: forward for 2s')
        r.forward()
        import time; time.sleep(2)
        r.stop()
    else:
        print('No robot object available (gpiozero missing or running on unsupported platform)')
