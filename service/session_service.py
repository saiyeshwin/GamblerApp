from utils.db import get_connection
from service.betting_service import BettingService
from models.session_status import SessionStatus
class SessionService:
    def __init__(self):
        self.bet_service = BettingService()

    def start_session(self, gambler_id):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            INSERT INTO gaming_sessions (gambler_id, status)
            VALUES (%s, %s)
        """, (gambler_id, SessionStatus.ACTIVE.value))
        connection.commit()
        session_id = cursor.lastrowid
        cursor.close()
        connection.close()
        return session_id

    def get_active_session(self, gambler_id):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
            SELECT * FROM gaming_sessions
            WHERE gambler_id = %s AND status = %s
        """, (gambler_id, SessionStatus.ACTIVE.value))
        session = cursor.fetchone()
        cursor.close()
        connection.close()
        return session

    def play_game(self, gambler_id, bet_amount):
        session = self.get_active_session(gambler_id)
        if not session:
            raise Exception("No active session")
        result = self.bet_service.place_bet(gambler_id, bet_amount)
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE gaming_sessions
            SET games_played = games_played + 1
            WHERE session_id = %s
        """, (session["session_id"],))
        connection.commit()
        cursor.close()
        connection.close()
        return result

    def check_session_end(self, gambler_id):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
            SELECT current_stake, win_limit, loss_limit
            FROM gambler_profiles
            WHERE gambler_id = %s
        """, (gambler_id,))
        g = cursor.fetchone()
        cursor.close()
        connection.close()
        if not g:
            return None
        if g["current_stake"] >= g["win_limit"]:
            return SessionStatus.ENDED_WIN
        if g["current_stake"] <= g["loss_limit"]:
            return SessionStatus.ENDED_LOSS
        return None

    def end_session(self, gambler_id, reason=SessionStatus.MANUAL_END):
        session = self.get_active_session(gambler_id)
        if not session:
            raise Exception("No active session")
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("""
            SELECT current_stake FROM gambler_profiles
            WHERE gambler_id = %s
        """, (gambler_id,))
        stake = cursor.fetchone()[0]
        cursor.execute("""
            UPDATE gaming_sessions
            SET status = %s,
                end_time = CURRENT_TIMESTAMP,
                final_stake = %s
            WHERE session_id = %s
        """, (reason.value, stake, session["session_id"]))
        connection.commit()
        cursor.close()
        connection.close()
        return reason