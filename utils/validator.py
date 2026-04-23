class InputValidator:
    @staticmethod
    def validate_username(username):
        if not username or username.strip() == "":
            raise ValueError("Username cannot be empty")

    @staticmethod
    def validate_initial_stake(stake):
        if stake is None or stake <= 0:
            raise ValueError("Initial stake must be positive")

    @staticmethod
    def validate_stake(amount):
        if amount is None or amount <= 0:
            raise ValueError("Amount must be positive")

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
