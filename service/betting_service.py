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
            outcome = "WIN"
            win_amount = bet_amount
            new_balance = self.stake_service.update_stake(gambler_id, bet_amount, TransactionType.BET_WIN)
        else:
            outcome = "LOSS"
            win_amount = 0
            new_balance = self.stake_service.update_stake(gambler_id, -bet_amount, TransactionType.BET_LOSS)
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
    def place_bet_with_strategy(self, gambler_id, strategy, probability=0.5, odds_type="FIXED"):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
            SELECT current_stake FROM gambler_profiles
            WHERE gambler_id = %s
        """, (gambler_id,))
        result = cursor.fetchone()

        if not result:
            raise Exception("Gambler not found")

        current_stake = result["current_stake"]

        bet_amount = strategy.get_bet_amount(current_stake)

        InputValidator.validate_bet_amount(bet_amount, current_stake)

        win = random.random() < probability
        stake_before = current_stake

        from service.odds_service import OddsService

        if win:
            outcome = "WIN"
            win_amount = OddsService.calculate_win_amount(
                bet_amount, probability, odds_type
            )

            self.stake_service.update_stake(gambler_id, -bet_amount, TransactionType.BET_PLACED)
            new_balance = self.stake_service.update_stake(gambler_id, win_amount, TransactionType.BET_WIN)

        else:
            outcome = "LOSS"
            win_amount = 0
            new_balance = self.stake_service.update_stake(gambler_id, -bet_amount, TransactionType.BET_LOSS)
    
        if hasattr(strategy, "update"):
            strategy.update(outcome)
    
        cursor.execute("""
            INSERT INTO bets 
            (gambler_id, bet_amount, win_amount, outcome, stake_before, stake_after)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (gambler_id, bet_amount, win_amount, outcome, stake_before, new_balance))

        connection.commit()
        cursor.close()
        connection.close()
        return {
            "outcome": outcome,
            "bet": bet_amount,
            "win_amount": win_amount,
            "new_balance": new_balance
        }   