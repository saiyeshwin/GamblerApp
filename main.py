from utils.db_setup import create_tables
from service.gambler_profile_service import GamblerProfileService
from service.stake_management_service import StakeManagementService
from service.betting_service import BettingService
from models.transaction_type import TransactionType
from service.session_service import SessionService
from service.analytics_service import AnalyticsService
from utils.safe_input import SafeInput
def main():
    create_tables()
    service = GamblerProfileService()
    stake_service = StakeManagementService()
    bet_service = BettingService()
    session_service = SessionService()
    analytics_service = AnalyticsService()
    while True:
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
        choice = input("Enter your choice: ")
        try:
            if choice == "1":
                username = input("Enter username: ")
                initial_stake = float(input("Enter initial stake: "))
                win_limit = float(input("Enter win limit: "))
                loss_limit = float(input("Enter loss limit: "))
                gambler_id = service.create_gambler(username, initial_stake, win_limit, loss_limit)
                print(f"Gambler created with ID: {gambler_id}")
            elif choice == "2":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                profile = service.get_gambler(gambler_id)
                if profile:
                    print("\n--- Gambler Details ---")
                    print(f"Name: {profile.username}")
                    print(f"Stake: {profile.current_stake}")
                    print(f"Bets: {profile.total_bets}")
                    print(f"Wins: {profile.total_wins}")
                    print(f"Losses: {profile.total_loss}")
                    print(f"Profit: {profile.total_profit}")
                else:
                    print("Gambler not found")
            elif choice == "3":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                new_name = input("Enter new username (leave blank to skip): ")
                if new_name.strip() == "":
                    new_name = None
                service.update_gambler(gambler_id, new_name)
                print("Updated successfully")
            elif choice == "4":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                service.reset_gambler(gambler_id)
                print("Profile reset successfully")
            elif choice == "5":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                stats = service.get_statistics(gambler_id)
                if stats:
                    print("\n--- Statistics ---")
                    for key, value in stats.items():
                        print(f"{key}: {value}")
                else:
                    print("Gambler not found")
            elif choice == "6":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                valid, message = service.validate_eligibility(gambler_id)
                print(message)
            elif choice == "7":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                amount = float(input("Enter deposit amount: "))
                new_balance = stake_service.update_stake(gambler_id, amount, TransactionType.DEPOSIT)
                print(f"New Balance: {new_balance}")
            elif choice == "8":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                amount = float(input("Enter withdrawal amount: "))
                new_balance = stake_service.update_stake(gambler_id, amount, TransactionType.WITHDRAWAL)
                print(f"New Balance: {new_balance}")
            elif choice == "9":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                transactions = stake_service.get_transactions(gambler_id)
                print("\n--- Transactions ---")
                for txn in transactions:
                    print(txn)
            elif choice == "10":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                amount = float(input("Enter bet amount: "))
                result = bet_service.place_bet(gambler_id, amount)
                print("\n--- Result ---")
                print(f"Outcome: {result['outcome']}")
                print(f"Win Amount: {result['win_amount']}")
                print(f"New Balance: {result['new_balance']}")
            elif choice == "11":
                gambler_id = int(input("Enter gambler ID: "))
                bets = bet_service.get_bets(gambler_id)
                print("\n--- Bet History ---")
                for b in bets:
                    print(b)
            elif choice == "12":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                session_id = session_service.start_session(gambler_id)
                print(f"Session started: {session_id}")
            elif choice == "13":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                amount = float(input("Enter bet amount: "))
                result = session_service.play_game(gambler_id, amount)
                print("\n--- Game Result ---")
                print(f"Outcome: {result['outcome']}")
                print(f"Win Amount: {result['win_amount']}")
                print(f"New Balance: {result['new_balance']}")
                end_status = session_service.check_session_end(gambler_id)
                if end_status:
                    session_service.end_session(gambler_id, end_status)
                    print(f"Session ended: {end_status.value}")
            elif choice == "14":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                reason = session_service.end_session(gambler_id)
                print(f"Session ended: {reason.value}")
            elif choice == "15":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                stats = analytics_service.get_stats(gambler_id)
                streaks = analytics_service.get_streaks(gambler_id)
                if not stats:
                    print("No betting data available")
                else:
                    print("\n--- Analytics ---")
                    for k, v in stats.items():
                        print(f"{k}: {v}")

                    print("\n--- Streaks ---")
                    for k, v in streaks.items():
                        print(f"{k}: {v}")
            elif choice == "16":
                print("Exiting...")
                break
            else:
                print("Invalid choice, try again")

        except ValueError:
            print("Invalid input type. Please enter correct values.")
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()