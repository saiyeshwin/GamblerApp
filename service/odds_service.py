class OddsService:
    @staticmethod
    def calculate_win_amount(bet_amount, probability, odds_type):
        if odds_type == "FIXED":
            return bet_amount * 2

        elif odds_type == "PROBABILITY":
            if probability == 0:
                return 0
            return bet_amount * (1 / probability)

        return bet_amount * 2