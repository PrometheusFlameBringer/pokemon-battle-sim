from flask import current_app, jsonify, Blueprint

simulator = Blueprint("sim", __name__)

@simulator.route('/poke/<team>/<num>')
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

@simulator.route('/move/<name>')
def use_move(name):
    pass
