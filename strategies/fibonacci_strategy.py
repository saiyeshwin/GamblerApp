from strategies.base_strategy import BettingStrategy

class FibonacciStrategy(BettingStrategy):
    def __init__(self, unit):
        self.unit = unit
        self.seq = [1, 1, 2, 3, 5, 8, 13, 21, 34]
        self.idx = 0

    def get_bet_amount(self, current_stake, context=None):
        return self.seq[self.idx] * self.unit

    def update(self, outcome):
        if outcome == "LOSS":
            self.idx = min(self.idx + 1, len(self.seq) - 1)
        else:
            self.idx = max(self.idx - 2, 0)