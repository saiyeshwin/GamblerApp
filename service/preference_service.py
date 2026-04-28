from utils.db import get_connection

class PreferenceService:
    def create_preferences(self, gambler_id):
        connection = get_connection()
        cursor = connection.cursor()
        cursor.execute("INSERT INTO betting_preferences (gambler_id) VALUES (%s)", (gambler_id,))
        connection.commit()
        cursor.close()
        connection.close()

    def get_preferences(self, gambler_id):
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM betting_preferences WHERE gambler_id = %s", (gambler_id,))
        result = cursor.fetchone()
        cursor.close()
        connection.close()
        return result