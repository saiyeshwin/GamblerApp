from utils.db import get_connection
from models.transaction_type import TransactionType
from utils.validator import InputValidator
class StakeManagementService:
    def record_transaction(self, gambler_id, txn_type, amount, new_balance):
        InputValidator.validate_stake(abs(amount))
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO stake_transactions 
            (gambler_id, transaction_type, amount, balance_after)
            VALUES (%s, %s, %s, %s)
        """, (gambler_id, txn_type.value, amount, new_balance))
        connection.commit()
        cursor.close()
        connection.close()

    def get_current_stake(self, gambler_id):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
            SELECT current_stake FROM gambler_profiles
            WHERE gambler_id = %s
        """, (gambler_id,))
        result = cursor.fetchone()
        cursor.close()
        connection.close()
        if not result:
            return None
        return result["current_stake"]

    def update_stake(self, gambler_id, amount_change, txn_type: TransactionType):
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
        current = result["current_stake"]
        new_balance = current + amount_change
        if new_balance < 0:
            cursor.close()
            connection.close()
            raise ValueError("Stake cannot go negative")
        cursor.execute("""
            UPDATE gambler_profiles
            SET current_stake = %s
            WHERE gambler_id = %s
        """, (new_balance, gambler_id))
        connection.commit()
        cursor.close()
        connection.close()
        self.record_transaction(gambler_id, txn_type, amount_change, new_balance)
        return new_balance

    def get_transactions(self, gambler_id):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
            SELECT * FROM stake_transactions
            WHERE gambler_id = %s
            ORDER BY created_at DESC
        """, (gambler_id,))
        results = cursor.fetchall()
        cursor.close()
        connection.close()
        return results