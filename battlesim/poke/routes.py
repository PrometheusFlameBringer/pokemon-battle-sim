from flask import Blueprint, current_app, jsonify

app = Blueprint('poke',__name__)

# Get Pokemon
@app.route('/poke/<team>/<num>')
def get_pokemon(team,num):
    team = bool(int(team))
    poke = (current_app.team2 if team else current_app.team1)[int(num)]
    data = poke.get_info()
    data['sprite'] = data['sprite'][f'{'back' if team else 'front'}_default']
    current_app.pokes[int(team)] = poke
    
    return jsonify(data)

@app.route('/poke/next/<team>')
def get_next_poke(team):
    team = int(team)
    is_user = bool(team)

    poke = (current_app.team2 if team else current_app.team1)
    for i in poke:
        if not i.is_dead():
            poke = i
            break

    data = poke.get_info()
    data['sprite'] = data['sprite'][f'{'back' if is_user else 'front'}_default']
    current_app.pokes[team] = poke

    return jsonify(data)

# Get HP
@app.route('/hp/<team>')
def get_hp(team):
    team = int(team)
    poke = current_app.pokes[int(team)]
    data = poke.get_info()
    data = {k:data[k] for k in ['cur_hp','max_hp']}

    return jsonify(data)