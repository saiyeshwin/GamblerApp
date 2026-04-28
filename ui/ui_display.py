from strategies.fixed_strategy import FixedAmountStrategy
from strategies.percentage_strategy import PercentageStrategy
from strategies.martingale_strategy import MartingaleStrategy
from strategies.reverse_martingale import ReverseMartingaleStrategy
from strategies.fibonacci_strategy import FibonacciStrategy
from strategies.dalembert_strategy import DalembertStrategy
from utils.safe_input import SafeInput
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
        print("16. Reset Strategy")
        print("17. Exit")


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
        print(f"Bet Amount: {result['bet']}") 
        print(f"Win Amount: {result['win_amount']}")
        print(f"New Balance: {result['new_balance']}")
    @staticmethod
    def show_message(msg):
        print(f"\n{msg}")
    @staticmethod
    def strategy_selection():
        
        print("\n--- Strategy ---")
        print("1. Fixed Strategy")
        print("2. Percentage Strategy")
        print("3. Martingale Strategy")
        print("4. Reverse Martingale")
        print("5. Fibonacci Strategy")
        print("6. D'Alembert Strategy")
        s = input("Choose strategy: ")
        if s == "1":
            amount = SafeInput.get_float("Enter fixed bet amount: ")
            return FixedAmountStrategy(amount)
        elif s == "2":
            percent = SafeInput.get_float("Enter percentage: ")
            return PercentageStrategy(percent / 100)
        elif s == "3":
            base = SafeInput.get_float("Enter base bet amount: ")
            return MartingaleStrategy(base)
        elif s == "4":
            base = SafeInput.get_float("Enter base bet amount: ")
            return ReverseMartingaleStrategy(base)
        elif s == "5":
            base = SafeInput.get_float("Enter base bet amount: ")
            return FibonacciStrategy(base)
        elif s == "6":
            base = SafeInput.get_float("Enter base bet amount: ")
            return DalembertStrategy(base)
        return None