import random

class Pokemon:
    def __init__(self, species, level, name = ""):
        self.name = name
        self.species = species
        self.level = level
        self.type1 = None
        self.type2 = None
        self.stats = PokeStats()
        self.currHP = 0
        self.moves = []
        self.set_base()

    def get_info(self):
        return  {'name':self.name if self.name != "" else self.species.species,
                 'species':self.species.species.title(),
                 'sprite':self.species.spriteset,
                 'moves':[i.stats.move.title() for i in self.moves],
                 'max_hp': self.get_maxHP(),
                 'cur_hp': self.get_currHP()}
    
    #Set base from species
    def set_base(self):
        self.set_stats()
        self.set_types()
        self.full_heal()

    def set_types(self):
        types = self.species.get_types()
        if len(types)>1:
            self.type2 = types[1]
        self.type1 = types[0]

    #Stats
    def rotate_stat(self, prefix):
        statKeys = list(self.stats.__dict__.keys())

        for i in statKeys:
            methodName = prefix + i
            method = getattr(self.stats, methodName)

            if prefix == "set_":
                method(self.num_check(i))
                continue
            if prefix == "get_":
                print(method())
                continue
    
    def set_stats(self, EVs=None):
        if EVs is None:
            EVs = {stat: 0 for stat in self.stats.__dict__.keys()}

        cur_stats = self.species.set_stats(EVs, self.level)
        for stat, value in cur_stats.items():
            self.set_stat(stat, value)

    def get_stats(self):
        self.rotate_stat("get_")
    
    def get_stat(self, stat=""):
        return getattr(self.stats, "get_" + self.stat_check(stat))()

    def set_stat(self, stat=None, value=None):
        stat = self.stat_check(stat)
        
        if value is None:
            value = self.num_check(stat)
        getattr(self.stats, "set_" + stat)(value)

    #Moves
    def add_move(self, stats, data, move):
        if len(self.moves) < 4:
            self.moves.append(Move(stats, data, move, self))
        else:
            print("Cannot add more than 4 moves.")

    def get_move(self, i):
        return self.moves[i]

    def get_random_move(self):
        return self.get_move(random.randrange(0,len(self.get_moves())))

    def if_hit(self, i):
        move = self.get_move(i)
        hit = random.randrange(1, 101)

        if move.get_accuracy() <= hit:
            return False

        return True        

    #Battle
    def get_currHP(self):
        return self.currHP

    def get_maxHP(self):
        return self.stats.get_hp()

    def get_moves(self):
        return self.moves

    def full_heal(self):
        self.currHP = self.get_maxHP()

    def dmg (self, damage):
        self.currHP -= damage
        if self.currHP < 0:
            self.currHP = 0

    #Error Handling
    def num_check(self, i):
            out = 0
            while True:
                try:
                    out = int(input(f"Enter value for {i}: "))
                except:
                    print("Invalid input please try again")
                else:
                    break
            return out
    
    def stat_check(self, stat=None):
        if stat:
            return stat.replace("-","_")
        stat = ""
        while True:
            if stat == "":
                stat = input("Enter stat: ")

            if stat in ["HP", "Atk", "Def", "SpAtk", "SpDef", "Spd"]:
                break

            print("Invalid input please try again")
            stat = input("Enter stat: ")
        return stat

class Move:
    def __init__(self, stats, data_dir, move_name:str, user:Pokemon, target:Pokemon = None):     
        self.stats = stats(move_name, user, data_dir)
        self.poke_type:str
        self.physical:str
        self.power:int
        self.accuracy :int
        self.pp:int
        self.priority:int
        self.user = user
        self.target = target
        self.set_move()

    def set_move(self):
        self.poke_type,self.physical,self.power,self.accuracy,self.pp,self.priority = self.stats.get_move_data()

    def get_name(self):
        return self.name

    def set_name(self, x):
        self.name = x

    def get_poke_type(self):
        return self.poke_type

    def set_poke_type(self, x):
        self.poke_type = x

    def get_physical(self):
        return self.physical

    def set_physical(self, x):
        self.physical = x

    def get_power(self):
        return self.power

    def set_power(self, x):
        self.power = x

    def get_accuracy(self):
        return self.accuracy

    def set_accuracy(self, x):
        self.accuracy = x

    def get_pp(self):
        return self.pp

    def set_pp(self, x):
        self.pp = x

    def get_priority(self):
        return self.priority

    def set_priority(self, x):
        self.priority = x

    def get_user(self):
        return self.user

    def set_user(self, x):
        self.user = x

    def get_target(self):
        return self.target

    def set_target(self, x):
        self.target = x

class PokeStats:
    def __init__(self):
        self.hp = 10
        self.attack = 10
        self.defense = 10
        self.special_attack = 10
        self.special_defense = 10
        self.speed = 10

    def set_hp(self, hp):
        self.hp = hp

    def set_attack(self, attack):
        self.attack = attack

    def set_defense(self, defense):
        self.defense = defense

    def set_special_attack(self, special_attack):
        self.special_attack = special_attack

    def set_special_defense(self, special_defense):
        self.special_defense = special_defense

    def set_speed(self, speed):
        self.speed = speed

    def get_hp(self):
        return self.hp

    def get_attack(self):
        return self.attack

    def get_defense(self):
        return self.defense
        
    def get_special_attack(self):
        return self.special_attack

    def get_special_defense(self):
        return self.special_defense
        
    def get_speed(self):
        return self.speed
    
