from src.checker import PasswordStrengthChecker
from src.generator import PasswordGenerator

def main():
    checker = PasswordStrengthChecker()
    generator = PasswordGenerator()
    
    while True:
        print("\n=== Password Strength Checker and Generator ===")
        print("1. Check password strength")
        print("2. Generate passwords")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ")
        
        if choice == "1":
            password = input("Enter password to check: ")
            result = checker.check_strength(password)
            
            print(f"\nPassword Strength: {result['strength']} ({result['score']}/10)")
            print(f"Entropy: {result['entropy']:.2f} bits")
            print("\nFeedback:")
            for feedback in result['feedback']:
                print(f"- {feedback}")
        
        elif choice == "2":
            try:
                length = int(input("Password length (default 12): ") or "12")
                count = int(input("Number of passwords to generate (default 5): ") or "5")
                
                use_upper = input("Include uppercase letters? (y/n, default y): ").lower() != 'n'
                use_digits = input("Include digits? (y/n, default y): ").lower() != 'n'
                use_special = input("Include special characters? (y/n, default y): ").lower() != 'n'
                
                passwords = generator.generate_multiple(
                    count=count,
                    length=length,
                    use_upper=use_upper,
                    use_digits=use_digits,
                    use_special=use_special
                )
                
                print("\nGenerated Passwords:")
                for i, password in enumerate(passwords, 1):
                    print(f"{i}. {password}")
            
            except ValueError as e:
                print(f"Error: {e}")
        
        elif choice == "3":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()