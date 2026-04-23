class InputValidator:

    @staticmethod
    def validate_initial_stake(stake):
        if stake is None or stake <= 0:
            raise ValueError("Initial stake must be positive")

    @staticmethod
    def validate_limits(win_limit, loss_limit):
        if loss_limit >= win_limit:
            raise ValueError("Loss limit must be less than win limit")

    @staticmethod
    def validate_username(username):
        if not username or username.strip() == "":
            raise ValueError("Username cannot be empty")