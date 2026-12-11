import os
from flask import Flask, render_template

def create_app():
    app = Flask(__name__)

    data_dir = os.path.join(app.root_path, "data")

    @app.route("/")
    def main():
        return render_template("index.html")

    

    return app
