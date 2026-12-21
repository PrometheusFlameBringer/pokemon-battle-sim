import os
from flask import Flask, render_template

def create_app():
    app = Flask(__name__)

    data_dir = os.path.join(app.root_path, "data")
    
    @app.route("/")
    def main():
        return render_template("index.html")

    from .api.api_connect import PokemonBase, MoveStats
    from .poke.pokemon import Pokemon
    from .routes import main

    app.register_blueprint(main)

    team1,team2 = [Pokemon(PokemonBase("Charmander", data_dir), 100, "Red"), Pokemon(PokemonBase("Bulbasaur", data_dir), 100, "Green")], [Pokemon(PokemonBase("Squirtle", data_dir), 100, "Blue")]

    #Team 1: Charmander
    team1[0].add_move(MoveStats, data_dir, "Ember")
    team1[0].add_move(MoveStats, data_dir, "Scratch")

    team1[1].add_move(MoveStats, data_dir, "Vine-Whip")
    team1[1].add_move(MoveStats, data_dir, "Tackle")

    #Team 2: Squirtle
    team2[0].add_move(MoveStats, data_dir, "Bubble")
    team2[0].add_move(MoveStats, data_dir, "Tackle")

    app.team1 = team1
    app.team2 = team2
    app.poke1 = team1[0]
    app.poke2 = team2[0]
    
    return app
