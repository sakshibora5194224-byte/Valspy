# patrol_mode.py - simple looped patrol using avoid_once
from behaviors.avoidance import avoid_once
import time

def simple_patrol():
    print('Starting simple patrol loop. Press Ctrl+C to stop.')
    try:
        while True:
            avoid_once()
            time.sleep(1)
    except KeyboardInterrupt:
        print('Patrol stopped by user.')
