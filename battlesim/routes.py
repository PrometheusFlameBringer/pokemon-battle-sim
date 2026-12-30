from flask import Blueprint, current_app, jsonify, render_template
from .calc.damage import Damage
from .moves import MoveFuncs
import random

app = Blueprint('main',__name__)

# Battle Screen
@app.route('/')
def start():
    return render_template('battle.html')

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

# Use Move
@app.route('/move/<move>')
def use_move(move):
    out = []
    move0 = current_app.pokes[0].get_random_move()
    move1 = current_app.pokes[1].get_move(int(move))

    moveQueue = MoveFuncs([move0,move1], current_app.pokes)

    for i in moveQueue:
        user, target = current_app.pokes if i == move0 else current_app.pokes[::-1]
        i.set_user(user)
        i.set_target(target)

        out.append(f"{user.name if user == current_app.pokes[1] else user.species.species.title()} used {i.stats.move.title()}.")

        if i.if_hit():
            dmg = Damage(user,target).calculate_damage(i)
            target.dmg(dmg)
        else:
            out.append("It missed.")

        out.append((0 if user == current_app.pokes[1] else 1))

        if target.is_dead():
            is_user = target == current_app.pokes[1]
            out.append([f"{target.name if is_user else target.species.species.title()} has fainted.", is_user])
            break

    return jsonify(out)
