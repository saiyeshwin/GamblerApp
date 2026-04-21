from utils.db_setup import create_tables
from service.gambler_profile_service import GamblerProfileService
def main():
    create_tables()
    service = GamblerProfileService()
    while True:
        print("\n---- Gambling App ----")
        print("1. Create Gambler")
        print("2. Get Gambler")
        print("3. Reset Gambler")
        print("4. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            username = input("Enter username: ")
            initial_stake = float(input("Enter initial stake: "))
            win_limit = float(input("Enter win limit: "))
            loss_limit = float(input("Enter loss limit: "))
            gambler_id = service.create_gambler(
                username, initial_stake, win_limit, loss_limit
            )
            print(f"Gambler created with ID: {gambler_id}")
        elif choice == "2":
            gambler_id = int(input("Enter gambler ID: "))
            profile = service.get_gambler(gambler_id)
            if profile:
                print("\n--- Gambler Details ---")
                profile.display()
            else:
                print("Gambler not found")
        elif choice == "3":
            gambler_id = int(input("Enter gambler ID: "))
            service.reset_gambler(gambler_id)
            print("Profile reset successfully")
        elif choice == "4":
            print("Exiting")
            break
        else:
            print("Invalid choice, try again")
if __name__ == "__main__":
    main()