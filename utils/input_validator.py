class InputValidator:
    @staticmethod
    def validate_stake(amount):
        if amount is None or amount <= 0:
            raise ValueError("Stake must be positive")

    @staticmethod
    def validate_bet_amount(amount, current_stake):
        if amount <= 0:
            raise ValueError("Bet must be positive")

        if amount > current_stake:
            raise ValueError("Bet exceeds current stake")

    @staticmethod
    def validate_limits(initial, win, loss):
        if win <= initial:
            raise ValueError("Win limit must be greater than initial stake")

        if loss >= initial:
            raise ValueError("Loss limit must be less than initial stake")

    @staticmethod
    def validate_probability(p):
        if p < 0 or p > 1:
            raise ValueError("Probability must be between 0 and 1")