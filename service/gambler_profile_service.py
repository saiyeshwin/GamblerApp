from models.gambler_profile import GamblerProfile
from utils.db import get_connection

class GamblerProfileService:

    def create_gambler(self, username, initial_stake, win_limit, loss_limit):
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
        if result:
            return GamblerProfile(
                result["username"],
                result["initial_stake"],
                result["win_limit"],
                result["loss_limit"],
                result["current_stake"],
                result["total_bets"],
                result["total_wins"],
                result["total_loss"],
                result["total_profit"]
            )
        return None

    def reset_gambler(self, gambler_id):
        connection = get_connection()
        cursor = connection.cursor()
        query = """
        UPDATE gambler_profiles 
        SET current_stake = initial_stake,
            total_bets = 0,
            total_wins = 0,
            total_loss = 0,
            total_profit = 0
        WHERE gambler_id = %s
        """
        cursor.execute(query, (gambler_id,))
        connection.commit()
        cursor.close()
        connection.close()