from strategies.base_strategy import BettingStrategy

class ReverseMartingaleStrategy(BettingStrategy):
    def __init__(self, base_bet):
        self.base_bet = base_bet
        self.current_bet = base_bet

    def get_bet_amount(self, current_stake, context=None):
        return self.current_bet

    def update(self, outcome):
        if outcome == "WIN":
            self.current_bet *= 2
        else:
            self.current_bet = self.base_bet