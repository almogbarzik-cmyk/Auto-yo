import time
import random

def get_random_yo():
    responses = ["yo", "YO", "yoo", "Yo to you too!", "Yo!!", "YoXD"]
    return responses[random.randint(0,5)]

def auto_yo():
    """
    Simulates an AutoYo console.
    
    When the user inputs "yo", the program waits a random time (0-60 seconds)
    and replies "Yo". Any other input results in an error message.
    """
    print("--- Welcome to AutoYo! ---")
    print("Type 'yo' to start!")
    print("-" * 28)

    while True:
        try:
            # Get user input and convert it to lowercase for flexibley matching
            user_input = input("Your Input (type 'yo'): ").strip().lower()

            if user_input == "yo" :
                # Generate a random waiting time between 0 and 60 seconds (inclusive)
                wait_time = random.randint(0, 60)
                
                print("wait...")
                
                # Pause the program execution for the random duration
                time.sleep(wait_time)
                
                # The response
                print(get_random_yo())
                
            else:
                # Handle invalid input
                print('Invalid input. Please only type in "yo".')
        
        except KeyboardInterrupt:
            # Handle Ctrl+C to exit the loop gracefully
            print("\nAutoYo session ended. Goodbye!")
            break
        except EOFError:
            # Handle end-of-file condition (e.g., input redirection ends)
            print("\nInput stream closed. Exiting.")
            break
        except Exception as e:
            # Catch any other unexpected errors
            print(f"An unexpected error occurred: {e}")
            break

if __name__ == "__main__":
    auto_yo()
