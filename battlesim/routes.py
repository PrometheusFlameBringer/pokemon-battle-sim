from flask import Blueprint, current_app, jsonify

main = Blueprint('main',__name__)

@main.route('/poke/<team>/<num>')
def get_pokemon(team,num):
    team = int(team)
    num = int(num)

    if team == 1:
        data = current_app.team1[num].get_info()
        data['sprite'] = data['sprite']['front_default']
    if team == 2:
        data = current_app.team2[num].get_info()
        data['sprite'] = data['sprite']['back_default']
    
    return jsonify(data)

@main.route('/move/<team>/<move>')
def use_move(team,move):

    pass