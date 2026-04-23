from utils.db import get_connection
from models.gambler_profile import GamblerProfile
from dto.gambler_statistics_dto import GamblerStatisticsDTO
from utils.validator import InputValidator


class GamblerProfileService:

    def create_gambler(self, username, initial_stake, win_limit, loss_limit):
        InputValidator.validate_username(username)
        InputValidator.validate_initial_stake(initial_stake)
        InputValidator.validate_limits(initial_stake, win_limit, loss_limit)
        connection = get_connection()
        cursor = connection.cursor()
        query = """
        INSERT INTO gambler_profiles 
        (username, initial_stake, current_stake, win_limit, loss_limit)
        VALUES (%s, %s, %s, %s, %s)
        """
        values = (username, initial_stake, initial_stake, win_limit, loss_limit)
        cursor.execute(query, values)
        connection.commit()
        gambler_id = cursor.lastrowid
        cursor.close()
        connection.close()
        return gambler_id


    def get_gambler(self, gambler_id):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        query = "SELECT * FROM gambler_profiles WHERE gambler_id = %s"
        cursor.execute(query, (gambler_id,))
        result = cursor.fetchone()
        cursor.close()
        connection.close()
        if not result:
            raise Exception("Gambler not found")
        return GamblerProfile(
            result["gambler_id"],
            result["username"],
            result["initial_stake"],
            result["win_limit"],
            result["loss_limit"],
            result["current_stake"],
            result["total_bets"],
            result["total_wins"],
            result["total_loss"],
            result["total_profit"],
            result["is_active"]
        )

    def update_gambler(self,gambler_id,username=None,win_limit=None,loss_limit=None):
        connection = get_connection()
        cursor = connection.cursor()
        if username:
            InputValidator.validate_username(username)
            cursor.execute(
                "UPDATE gambler_profiles SET username=%s WHERE gambler_id=%s",
                (username, gambler_id)
            )
        if win_limit and loss_limit:
            InputValidator.validate_limits(win_limit, loss_limit)
            cursor.execute(
                "UPDATE gambler_profiles SET win_limit=%s, loss_limit=%s WHERE gambler_id=%s",
                (win_limit, loss_limit, gambler_id)
            )
        connection.commit()
        cursor.close()
        connection.close()

    def reset_gambler(self, gambler_id):
        gambler = self.get_gambler(gambler_id)
        ratio = gambler.initial_stake / max(gambler.current_stake, 1)
        new_win_limit = gambler.win_limit * ratio
        new_loss_limit = gambler.loss_limit * ratio
        connection = get_connection()
        cursor = connection.cursor()
        query = """
        UPDATE gambler_profiles 
        SET current_stake = initial_stake,
            total_bets = 0,
            total_wins = 0,
            total_loss = 0,
            total_profit = 0,
            win_limit = %s,
            loss_limit = %s
        WHERE gambler_id = %s
        """
        cursor.execute(query, (new_win_limit, new_loss_limit, gambler_id))
        connection.commit()
        cursor.close()
        connection.close()

    def get_statistics(self, gambler_id):
        gambler = self.get_gambler(gambler_id)
        return GamblerStatisticsDTO(gambler).__dict__

    def validate_eligibility(self, gambler_id, min_stake=100):
        gambler = self.get_gambler(gambler_id)
        if not gambler.is_active:
            return False, "Account inactive"
        if gambler.current_stake < min_stake:
            return False, "Insufficient stake"
        if gambler.current_stake <= gambler.loss_limit:
            return False, "Loss limit reached"
        if gambler.current_stake >= gambler.win_limit:
            return False, "Win limit reached"
        return True, "Eligible"