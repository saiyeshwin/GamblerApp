class GamblerProfile:
    def __init__(self,gambler_id,username,initial_stake,win_limit,loss_limit,current_stake=0,
                 total_bets=0,total_wins=0,total_loss=0,total_profit=0,is_active=True):
        self.gambler_id = gambler_id
        self.username = username
        self.initial_stake = initial_stake
        self.win_limit = win_limit
        self.loss_limit = loss_limit
        self.current_stake = current_stake
        self.total_bets = total_bets
        self.total_wins = total_wins
        self.total_loss = total_loss
        self.total_profit = total_profit
        self.is_active = is_active