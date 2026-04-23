from utils.db import get_connection


class AnalyticsService:
    def get_stats(self, gambler_id):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
            SELECT 
                COUNT(*) as total_bets,
                SUM(CASE WHEN outcome = 'WIN' THEN 1 ELSE 0 END) as wins,
                SUM(CASE WHEN outcome = 'LOSS' THEN 1 ELSE 0 END) as losses,
                SUM(win_amount) as total_winnings,
                SUM(bet_amount) as total_bet_amount
            FROM bets
            WHERE gambler_id = %s
        """, (gambler_id,))
        result = cursor.fetchone()
        cursor.close()
        connection.close()
        if not result or result["total_bets"] == 0:
            return None
        total_bets = result["total_bets"]
        wins = result["wins"] or 0
        losses = result["losses"] or 0
        total_winnings = result["total_winnings"] or 0
        total_bet_amount = result["total_bet_amount"] or 0
        win_rate = wins / total_bets
        net_profit = total_winnings - total_bet_amount
        roi = (net_profit / total_bet_amount) if total_bet_amount > 0 else 0
        return {
            "total_bets": total_bets,
            "wins": wins,
            "losses": losses,
            "win_rate": round(win_rate, 2),
            "net_profit": net_profit,
            "roi": round(roi, 2)
        }

    def get_streaks(self, gambler_id):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("""
            SELECT outcome FROM bets
            WHERE gambler_id = %s
            ORDER BY created_at
        """, (gambler_id,))
        bets = cursor.fetchall()
        cursor.close()
        connection.close()
        if not bets:
            return None
        max_win_streak = 0
        max_loss_streak = 0
        current_win_streak = 0
        current_loss_streak = 0
        for b in bets:
            if b["outcome"] == "WIN":
                current_win_streak += 1
                current_loss_streak = 0
            else:
                current_loss_streak += 1
                current_win_streak = 0
            max_win_streak = max(max_win_streak, current_win_streak)
            max_loss_streak = max(max_loss_streak, current_loss_streak)
        return {
            "max_win_streak": max_win_streak,
            "max_loss_streak": max_loss_streak,
            "current_win_streak": current_win_streak,
            "current_loss_streak": current_loss_streak
        }