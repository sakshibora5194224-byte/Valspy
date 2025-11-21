# web dashboard - minimal Flask app
from flask import Flask, render_template
import os

def create_app():
    app = Flask(__name__, static_folder='static', template_folder='templates')

    @app.route('/')
    def index():
        status = {'robot':'ready'}
        return render_template('index.html', status=status)

    return app
