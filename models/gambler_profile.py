class GamblerProfile:
    def __init__(self, username, initial_stake, win_limit, loss_limit,
             current_stake=None, total_bets=0, total_wins=0,
             total_loss=0, total_profit=0):
        self.username = username
        self.initial_stake = initial_stake
        self.current_stake = current_stake if current_stake is not None else initial_stake
        self.win_limit = win_limit
        self.loss_limit = loss_limit
        self.total_bets = total_bets
        self.total_wins = total_wins
        self.total_loss = total_loss
        self.total_profit = total_profit

    def display(self):
        print(f"Name: {self.username}")
        print(f"Stake: {self.current_stake}")