from flask import Flask
import os

def create_app():
    app = Flask(__name__)

    data_dir = os.path.join(app.root_path, "data")

    from .api.api_connect import PokemonBase, MoveStats
    from .poke.pokemon import Pokemon
    from .routes import app as main
    from .poke.routes import app as poke

    [app.register_blueprint(i) for i in [main, poke]]

    team1,team2 = [Pokemon(PokemonBase("Charmander", data_dir), 100, "Red"), Pokemon(PokemonBase("Bulbasaur", data_dir), 100, "Green")], [Pokemon(PokemonBase("Squirtle", data_dir), 100, "Blue"), Pokemon(PokemonBase("Fuecoco", data_dir), 100, "Blood")]

    #Team 1:
    team1[0].add_move(MoveStats, data_dir, "Ember")
    team1[0].add_move(MoveStats, data_dir, "Scratch")

    team1[1].add_move(MoveStats, data_dir, "Vine-Whip")
    team1[1].add_move(MoveStats, data_dir, "Tackle")

    #Team 2
    team2[0].add_move(MoveStats, data_dir, "Bubble")
    team2[0].add_move(MoveStats, data_dir, "Tackle")

    team1[0].add_move(MoveStats, data_dir, "Ember")
    team1[0].add_move(MoveStats, data_dir, "Tackle")

    app.team1 = team1
    app.team2 = team2
    app.pokes = [team1[0],team2[0]]
    
    return app
