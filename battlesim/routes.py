from flask import Blueprint, current_app, jsonify

main = Blueprint('main',__name__)

@main.route('/poke/<team>/<num>')
def get_pokemon(team,num):
    team = int(team)
    poke = (current_app.team1 if team == 1 else current_app.team2)[int(num)]
    data = poke.get_info()
    data['sprite'] = data['sprite']['front_default' if team == 1 else 'back_default']
    current_app.pokes[0 if team == 1 else 1] = poke
    
    return jsonify(data)

@main.route('/move/<team>/<move>')
def use_move(team,move):
    if current_app.pokes[int(team)].if_hit(int(move)):
        return 'Hit'
    return 'Miss'