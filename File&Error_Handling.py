def main():
    
    def save_user_to_file(username, age):
        
        try:
            with open("users.txt", "a") as file:
                file.write(f"{username} - {age}\n")
            return True
        except IOError as e:
            print(f"Error writing to file: {e}")
            return False
    
    def display_all_users():
       
        try:
            with open("users.txt", "r") as file:
                users = file.readlines()
            
            if not users:
                print("\nNo users found in the database.")
            else:
                print("\n" + "="*40)
                print("SAVED USERS:")
                print("="*40)
                for user in users:
                    print(user.strip())
                print("="*40)
        except FileNotFoundError:
            print("\nNo users found. The file doesn't exist yet.")
        except IOError as e:
            print(f"Error reading file: {e}")
    
    # Main program loop
    print("="*40)
    print("USER REGISTRATION SYSTEM")
    print("="*40)
    
    while True:
        try:
            username = input("\nEnter username: ").strip()
            
            if not username:
                raise ValueError("Username cannot be empty!")
            
            age_input = input("Enter age: ").strip()
        
            if not age_input:
                raise ValueError("Age cannot be empty!")
            
            age = int(age_input)
            
            if age <= 0:
                raise ValueError("Age must be a positive number!")
            
            if age > 150:
                raise ValueError("Age seems unrealistic! Please enter a valid age (1-150).")
            
            
            if save_user_to_file(username, age):
                print(f"\n✓ User '{username}' saved successfully!")
            
            
            continue_input = input("\nDo you want to add another user? (yes/no): ").strip().lower()
            if continue_input not in ['yes', 'y']:
                break
                
        except ValueError as e:
            print(f"❌ Input Error: {e}")
            print("Please try again.\n")
        except Exception as e:
            print(f"❌ Unexpected Error: {e}")
            print("Please try again.\n")
    
    display_all_users()
    
    print("\n" + "="*40)
    print("System complete.")
    print("="*40)

if __name__ == "__main__":
    main()