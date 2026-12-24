from flask import Blueprint, current_app, jsonify, render_template
from .calc.damage import Damage
import random

main = Blueprint('main',__name__)

# Battle Screen
@main.route('/')
def start():
    return render_template('battle.html')

# Get Pokemon
@main.route('/poke/<team>/<num>')
def get_pokemon(team,num):
    team = int(team)
    poke = (current_app.team1 if team == 1 else current_app.team2)[int(num)]
    data = poke.get_info()
    data['sprite'] = data['sprite']['front_default' if team == 1 else 'back_default']
    current_app.pokes[0 if team == 1 else 1] = poke
    
    return jsonify(data)

# Get HP
@main.route('/hp/<team>')
def get_hp(team):
    team = int(team)
    poke = current_app.pokes[int(team)]
    data = poke.get_info()
    data = {k:data[k] for k in ['cur_hp','max_hp']}

    return jsonify(data)

# Use Move
@main.route('/move/<move>')
def use_move(move):
    out = []
    move0 = current_app.pokes[0].get_random_move()
    move1 = current_app.pokes[1].get_move(int(move))

    moveQueue = set_queue(set_prio([move0,move1]))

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

        if target.is_dead():
            out.append(f"{target.name if target == current_app.pokes[1] else target.species.species.title()} has fainted.")
            break

        out.append((0 if user == current_app.pokes[1] else 1))

    return jsonify(out)

# Move Queue setup
def set_prio(moves):
    out = {}

    for i in range(2):
        prio = moves[i].get_priority()
        spd = current_app.pokes[i].get_stat("speed")

        if prio not in list(out.keys()): #Check if priority has value
            out[prio] = {spd:[moves[i]]}
            continue

        if spd not in list(out[prio].keys()): #Check if Speed has value
            out[prio][spd] = [moves[i]]
            continue

        out[prio][spd].append(moves[i])
        random.shuffle(out[prio][spd])
    
    return out

def set_queue(moves):
    if isinstance(moves, dict):
        result = []
        for key in sorted(moves, reverse=True):
            result.extend(set_queue(moves[key]))
        return result

    if isinstance(moves, list):
        result = []
        for item in moves:
            result.extend(set_queue(item))
        return result

    return [moves]
