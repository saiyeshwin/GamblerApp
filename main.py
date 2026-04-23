from utils.db_setup import create_tables
from service.gambler_profile_service import GamblerProfileService
from service.stake_management_service import StakeManagementService
from service.betting_service import BettingService
from models.transaction_type import TransactionType
from service.session_service import SessionService
from service.analytics_service import AnalyticsService
from utils.safe_input import SafeInput
from ui.ui_display import GameDisplay


def main():
    create_tables()
    service = GamblerProfileService()
    stake_service = StakeManagementService()
    bet_service = BettingService()
    session_service = SessionService()
    analytics_service = AnalyticsService()
    while True:
        GameDisplay.show_menu()
        choice = input("Enter your choice: ")
        try:
            if choice == "1":
                username = input("Enter username: ")
                initial_stake = SafeInput.get_float("Enter initial stake: ")
                win_limit = SafeInput.get_float("Enter win limit: ")
                loss_limit = SafeInput.get_float("Enter loss limit: ")
                gambler_id = service.create_gambler(username, initial_stake, win_limit, loss_limit)
                GameDisplay.show_message(f"Gambler created with ID: {gambler_id}")

            elif choice == "2":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                profile = service.get_gambler(gambler_id)
                if profile:
                    GameDisplay.show_gambler(profile)
                else:
                    GameDisplay.show_message("Gambler not found")

            elif choice == "3":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                new_name = input("Enter new username (leave blank to skip): ")
                if new_name.strip() == "":
                    new_name = None
                service.update_gambler(gambler_id, new_name)
                GameDisplay.show_message("Updated successfully")

            elif choice == "4":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                service.reset_gambler(gambler_id)
                GameDisplay.show_message("Profile reset successfully")

            elif choice == "5":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                stats = service.get_statistics(gambler_id)
                if stats:
                    GameDisplay.show_stats(stats)
                else:
                    GameDisplay.show_message("Gambler not found")

            elif choice == "6":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                valid, message = service.validate_eligibility(gambler_id)
                GameDisplay.show_message(message)

            elif choice == "7":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                amount = SafeInput.get_float("Enter deposit amount: ")
                new_balance = stake_service.update_stake(gambler_id, amount, TransactionType.DEPOSIT)
                GameDisplay.show_message(f"New Balance: {new_balance}")

            elif choice == "8":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                amount = SafeInput.get_float("Enter withdrawal amount: ")
                new_balance = stake_service.update_stake(gambler_id, -amount, TransactionType.WITHDRAWAL)
                GameDisplay.show_message(f"New Balance: {new_balance}")

            elif choice == "9":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                transactions = stake_service.get_transactions(gambler_id)
                GameDisplay.show_transactions(transactions)

            elif choice == "10":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                print("\n--- Betting Mode ---")
                print("1. Manual Bet")
                print("2. Strategy Bet")
                mode = input("Choose mode: ")
                if mode == "1":
                    amount = SafeInput.get_float("Enter bet amount: ")
                    result = bet_service.place_bet(gambler_id, amount)
                    GameDisplay.show_result(result)
                elif mode == "2":
                    print("\n--- Strategy ---")
                    print("1. Fixed Strategy")
                    print("2. Percentage Strategy")
                    print("3. Martingale Strategy")

                    s = input("Choose strategy: ")
                    if s == "1":
                        from strategies.fixed_strategy import FixedAmountStrategy
                        amount = SafeInput.get_float("Enter fixed bet amount: ")
                        strategy = FixedAmountStrategy(amount)

                    elif s == "2":
                        from strategies.percentage_strategy import PercentageStrategy
                        percent = SafeInput.get_float("Enter percentage (e.g., 10 for 10%): ")
                        strategy = PercentageStrategy(percent / 100)

                    elif s == "3":
                        from strategies.martingale_strategy import MartingaleStrategy
                        base = SafeInput.get_float("Enter base bet amount: ")
                        strategy = MartingaleStrategy(base)

                    else:
                        GameDisplay.show_message("Invalid strategy")
                        continue

                    print("\n--- Odds Type ---")
                    print("1. Fixed (2x)")
                    print("2. Probability Based")
                    o = input("Choose odds: ")
                    if o == "1":
                        odds_type = "FIXED"
                    elif o == "2":
                        odds_type = "PROBABILITY"
                    else:
                        odds_type = "FIXED"
                    result = bet_service.place_bet_with_strategy(gambler_id,strategy,probability=0.5,odds_type=odds_type)
                    GameDisplay.show_result(result)

                else:
                    GameDisplay.show_message("Invalid mode")

            elif choice == "11":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                bets = bet_service.get_bets(gambler_id)
                GameDisplay.show_bets(bets)

            elif choice == "12":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                session_id = session_service.start_session(gambler_id)
                GameDisplay.show_message(f"Session started: {session_id}")

            elif choice == "13":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                amount = SafeInput.get_float("Enter bet amount: ")
                result = session_service.play_game(gambler_id, amount)
                GameDisplay.show_result(result)
                end_status = session_service.check_session_end(gambler_id)
                if end_status:
                    session_service.end_session(gambler_id, end_status)
                    GameDisplay.show_message(f"Session ended: {end_status.value}")

            elif choice == "14":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                reason = session_service.end_session(gambler_id)
                GameDisplay.show_message(f"Session ended: {reason.value}")

            elif choice == "15":
                gambler_id = SafeInput.get_int("Enter gambler ID: ")
                stats = analytics_service.get_stats(gambler_id)
                streaks = analytics_service.get_streaks(gambler_id)
                if not stats:
                    GameDisplay.show_message("No betting data available")
                else:
                    GameDisplay.show_message("--- Analytics ---")
                    GameDisplay.show_stats(stats)
                    GameDisplay.show_message("--- Streaks ---")
                    for k, v in streaks.items():
                        print(f"{k}: {v}")

            elif choice == "16":
                GameDisplay.show_message("Exiting...")
                break

            else:
                GameDisplay.show_message("Invalid choice, try again")

        except ValueError as e:
            GameDisplay.show_message(str(e))
        except Exception as e:
            GameDisplay.show_message(f"Error: {e}")


if __name__ == "__main__":
    main()