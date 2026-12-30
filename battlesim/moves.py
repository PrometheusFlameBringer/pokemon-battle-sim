import random

class MoveFuncs(list):
    def __init__(self, moves, pokes):
        self.pokes = pokes
        super().__init__(self.set_queue(self.set_prio(moves)))

    def set_prio(self, moves):
        out = {}

        for i in range(2):
            prio = moves[i].get_priority()
            spd = self.pokes[i].get_stat("speed")

            if prio not in list(out.keys()): #Check if priority has value
                out[prio] = {spd:[moves[i]]}
                continue

            if spd not in list(out[prio].keys()): #Check if Speed has value
                out[prio][spd] = [moves[i]]
                continue

            out[prio][spd].append(moves[i])
            random.shuffle(out[prio][spd])
        
        return out

    def set_queue(self, moves):
        if isinstance(moves, dict):
            result = []
            for key in sorted(moves, reverse=True):
                result.extend(self.set_queue(moves[key]))
            return result

        if isinstance(moves, list):
            result = []
            for item in moves:
                result.extend(self.set_queue(item))
            return result

        return [moves]
