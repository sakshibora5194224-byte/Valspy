# main_advanced.py - entrypoint for valspy_robot (SARAS)
import os
from threading import Thread
from time import sleep
from web_dashboard.app import create_app

def start_dashboard():
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=False)

def start_behaviors():
    from behaviors.patrol_mode import simple_patrol
    simple_patrol()

if __name__ == '__main__':
    print('Starting valspy_robot...')
    # start dashboard in a separate thread
    t = Thread(target=start_dashboard, daemon=True)
    t.start()
    # start behaviors (blocking)
    start_behaviors()
