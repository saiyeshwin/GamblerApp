from utils.db_setup import create_tables
from service.gambler_profile_service import GamblerProfileService


def main():
    create_tables()
    service = GamblerProfileService()

    while True:
        print("\n---- Gambling App ----")
        print("1. Create Gambler")
        print("2. Get Gambler")
        print("3. Update Gambler")
        print("4. Reset Gambler")
        print("5. View Statistics")
        print("6. Validate Eligibility")
        print("7. Exit")

        choice = input("Enter your choice: ")

        try:
            # 🔹 CREATE
            if choice == "1":
                username = input("Enter username: ")
                initial_stake = float(input("Enter initial stake: "))
                win_limit = float(input("Enter win limit: "))
                loss_limit = float(input("Enter loss limit: "))

                gambler_id = service.create_gambler(
                    username, initial_stake, win_limit, loss_limit
                )
                print(f"Gambler created with ID: {gambler_id}")

            # 🔹 GET
            elif choice == "2":
                gambler_id = int(input("Enter gambler ID: "))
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

            # 🔹 UPDATE
            elif choice == "3":
                gambler_id = int(input("Enter gambler ID: "))
                new_name = input("Enter new username (leave blank to skip): ")

                if new_name.strip() == "":
                    new_name = None

                service.update_gambler(gambler_id, new_name)
                print("Updated successfully")

            # 🔹 RESET
            elif choice == "4":
                gambler_id = int(input("Enter gambler ID: "))
                service.reset_gambler(gambler_id)
                print("Profile reset successfully")

            # 🔹 STATS
            elif choice == "5":
                gambler_id = int(input("Enter gambler ID: "))
                stats = service.get_statistics(gambler_id)

                if stats:
                    print("\n--- Statistics ---")
                    for key, value in stats.items():
                        print(f"{key}: {value}")
                else:
                    print("Gambler not found")

            # 🔹 ELIGIBILITY
            elif choice == "6":
                gambler_id = int(input("Enter gambler ID: "))
                valid, message = service.validate_eligibility(gambler_id)
                print(message)

            # 🔹 EXIT
            elif choice == "7":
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

