# ultrasonic_gpiozero.py - simple distance reading using gpiozero DistanceSensor
try:
    from gpiozero import DistanceSensor
except Exception as e:
    DistanceSensor = None
    print('gpiozero DistanceSensor not available:', e)

def get_distance(trigger=25, echo=24):
    if DistanceSensor is None:
        print('DistanceSensor not available')
        return None
    sensor = DistanceSensor(echo=echo, trigger=trigger)
    try:
        return sensor.distance * 100  # cm
    except Exception as e:
        print('Read error', e)
        return None

if __name__ == '__main__':
    print('Distance:', get_distance())
