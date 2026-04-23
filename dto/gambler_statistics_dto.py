class GamblerStatisticsDTO:
    def __init__(self, gambler):
        self.name = gambler.username
        self.current_stake = gambler.current_stake
        self.total_bets = gambler.total_bets
        self.total_wins = gambler.total_wins
        self.total_losses = gambler.total_loss
        self.total_profit = gambler.total_profit
        if gambler.total_bets > 0:
            self.win_rate=gambler.total_wins / gambler.total_bets
        else:
            self.win_rate=0
        self.threshold_status = self.get_threshold_status(gambler)

    def get_threshold_status(self, gambler):
        if gambler.current_stake >= gambler.win_limit:
            return "WIN_LIMIT_REACHED"
        elif gambler.current_stake <= gambler.loss_limit:
            return "LOSS_LIMIT_REACHED"
        return "ACTIVE"