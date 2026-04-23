class GameDisplay:

    @staticmethod
    def show_menu():
        print("\n---- Gambling App ----")
        print("1. Create Gambler")
        print("2. Get Gambler")
        print("3. Update Gambler")
        print("4. Reset Gambler")
        print("5. View Statistics")
        print("6. Validate Eligibility")
        print("7. Deposit")
        print("8. Withdraw")
        print("9. View Transactions")
        print("10. Place Bet")
        print("11. View Bets")
        print("12. Start Session")
        print("13. Play Game")
        print("14. End Session")
        print("15. View Analytics")
        print("16. Exit")

    @staticmethod
    def show_gambler(profile):
        print("\n--- Gambler Details ---")
        print(f"Name: {profile.username}")
        print(f"Stake: {profile.current_stake}")
        print(f"Bets: {profile.total_bets}")
        print(f"Wins: {profile.total_wins}")
        print(f"Losses: {profile.total_loss}")
        print(f"Profit: {profile.total_profit}")

    @staticmethod
    def show_stats(stats):
        print("\n--- Statistics ---")
        for k, v in stats.items():
            print(f"{k}: {v}")

    @staticmethod
    def show_transactions(transactions):
        print("\n--- Transactions ---")
        for t in transactions:
            print(t)

    @staticmethod
    def show_bets(bets):
        print("\n--- Bet History ---")
        for b in bets:
            print(b)

    @staticmethod
    def show_result(result):
        print("\n--- Result ---")
        print(f"Outcome: {result['outcome']}")
        print(f"Win Amount: {result['win_amount']}")
        print(f"New Balance: {result['new_balance']}")

    @staticmethod
    def show_message(msg):
        print(f"\n{msg}")