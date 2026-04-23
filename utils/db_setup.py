from utils.db import get_connection
import mysql.connector
def create_tables():
    connection = get_connection()
    cursor = connection.cursor()
    try:
        query1 = """
        CREATE TABLE IF NOT EXISTS gambler_profiles (
            gambler_id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(100) NOT NULL,
            initial_stake DOUBLE NOT NULL CHECK (initial_stake > 0),
            current_stake DOUBLE NOT NULL,
            win_limit DOUBLE NOT NULL,
            loss_limit DOUBLE NOT NULL,
            total_bets INT DEFAULT 0,
            total_wins INT DEFAULT 0,
            total_loss INT DEFAULT 0,
            total_profit DOUBLE DEFAULT 0,
            is_active BOOLEAN DEFAULT TRUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """
        query2 = """
        CREATE TABLE IF NOT EXISTS betting_preferences (
            preference_id INT AUTO_INCREMENT PRIMARY KEY,
            gambler_id INT UNIQUE,
            min_bet DOUBLE DEFAULT 10,
            max_bet DOUBLE DEFAULT 1000,
            auto_play BOOLEAN DEFAULT FALSE,
            FOREIGN KEY (gambler_id) REFERENCES gambler_profiles(gambler_id)
                ON DELETE CASCADE
        )
        """
        query3 = """
        CREATE TABLE IF NOT EXISTS stake_transactions (
            transaction_id INT AUTO_INCREMENT PRIMARY KEY,
            gambler_id INT NOT NULL,
            transaction_type VARCHAR(20) NOT NULL,
            amount DOUBLE NOT NULL,
            balance_after DOUBLE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (gambler_id) REFERENCES gambler_profiles(gambler_id)
                ON DELETE CASCADE
        )
        """
        query4 = """
        CREATE TABLE IF NOT EXISTS bets (
            bet_id INT AUTO_INCREMENT PRIMARY KEY,
            gambler_id INT NOT NULL,
            bet_amount DOUBLE NOT NULL,
            win_amount DOUBLE,
            outcome VARCHAR(10),
            stake_before DOUBLE,
            stake_after DOUBLE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (gambler_id) REFERENCES gambler_profiles(gambler_id)
                ON DELETE CASCADE
        )
        """
        query5 = """
        CREATE TABLE IF NOT EXISTS gaming_sessions (
            session_id INT AUTO_INCREMENT PRIMARY KEY,
            gambler_id INT NOT NULL,
            start_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            end_time TIMESTAMP NULL,
            status VARCHAR(20),
            games_played INT DEFAULT 0,
            final_stake DOUBLE,
            FOREIGN KEY (gambler_id) REFERENCES gambler_profiles(gambler_id)
                ON DELETE CASCADE
        )
        """
        cursor.execute(query1)
        cursor.execute(query2)
        cursor.execute(query3)
        cursor.execute(query4)
        cursor.execute(query5)
        connection.commit()
        print("Tables created successfully.")

    except mysql.connector.Error as err:
        print(f"Failed to create tables: {err}")

    finally:
        cursor.close()
        connection.close()