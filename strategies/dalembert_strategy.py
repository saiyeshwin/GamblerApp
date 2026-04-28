from strategies.base_strategy import BettingStrategy

class DalembertStrategy(BettingStrategy):
    def __init__(self, unit):
        self.unit = unit
        self.current_bet = unit

    def get_bet_amount(self, current_stake, context=None):
        return self.current_bet

    def update(self, outcome):
        if outcome == "LOSS":
            self.current_bet += self.unit
        else:
            self.current_bet = max(self.unit, self.current_bet - self.unit)