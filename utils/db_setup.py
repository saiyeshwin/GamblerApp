from utils.db import get_connection
def create_tables():
    connection = get_connection()
    cursor = connection.cursor()
    query = """
    CREATE TABLE IF NOT EXISTS gambler_profiles (
        gambler_id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(100) NOT NULL,
        initial_stake DOUBLE NOT NULL,
        current_stake DOUBLE NOT NULL,
        win_limit DOUBLE NOT NULL,
        loss_limit DOUBLE NOT NULL,
        total_bets INT DEFAULT 0,
        total_wins INT DEFAULT 0,
        total_loss INT DEFAULT 0,
        total_profit DOUBLE DEFAULT 0
    )
    """
    cursor.execute(query)
    connection.commit()
    cursor.close()
    connection.close()