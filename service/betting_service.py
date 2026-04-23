import random
from utils.db import get_connection
from service.stake_management_service import StakeManagementService
from models.transaction_type import TransactionType
from utils.validator import InputValidator

class BettingService:
    def __init__(self):
        self.stake_service = StakeManagementService()

    def place_bet(self, gambler_id, bet_amount):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
            SELECT current_stake FROM gambler_profiles
            WHERE gambler_id = %s
        """, (gambler_id,))
        result = cursor.fetchone()

        if not result:
            cursor.close()
            connection.close()
            raise Exception("Gambler not found")
        current_stake = result["current_stake"]
        InputValidator.validate_bet_amount(bet_amount, current_stake)
        if bet_amount > current_stake:
            cursor.close()
            connection.close()
            raise ValueError("Insufficient stake")
        win = random.random() < 0.5
        stake_before = current_stake
        if win:
            win_amount = bet_amount * 2
            new_balance = self.stake_service.update_stake(gambler_id, bet_amount, TransactionType.BET_WIN)
            outcome = "WIN"
        else:
            win_amount = 0
            new_balance = self.stake_service.update_stake(gambler_id, -bet_amount, TransactionType.BET_LOSS)
            outcome = "LOSS"
        cursor.execute("""
            INSERT INTO bets 
            (gambler_id, bet_amount, win_amount, outcome, stake_before, stake_after)
            VALUES (%s, %s, %s, %s, %s, %s)
        """,(gambler_id,bet_amount,win_amount,outcome,stake_before,new_balance))
        connection.commit()
        cursor.close()
        connection.close()
        return {
            "outcome": outcome,
            "bet": bet_amount,
            "win_amount": win_amount,
            "new_balance": new_balance
        }
    def get_bets(self, gambler_id):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
            SELECT * FROM bets
            WHERE gambler_id = %s
            ORDER BY created_at DESC
        """, (gambler_id,))
        results = cursor.fetchall()
        cursor.close()
        connection.close()
        return results