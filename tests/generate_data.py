import csv
import random

FILENAME = "data.csv"
ROWS = 100  # Small file for quick testing

print(f"Generating {FILENAME} with {ROWS} rows...")

with open(FILENAME, 'w', newline='') as f:
    writer = csv.writer(f)
    # Write Header
    writer.writerow(["user_id", "email", "age", "status"])

    for i in range(1, ROWS + 1):
        # Default valid values
        user_id = str(i)
        email = f"user{i}@example.com"
        age = str(random.randint(20, 60))
        status = "active"

        # Inject RANDOM ERRORS to test the validator
        roll = random.random()
        
        if roll < 0.10: 
            # Error 1: Invalid Email (10% chance)
            email = f"user{i}-missing-at-symbol.com"
            
        elif roll < 0.20:
            # Error 2: Negative ID (10% chance)
            user_id = str(-1 * i)
            
        elif roll < 0.30:
            # Error 3: Age is text instead of number (10% chance)
            age = "twenty"

        writer.writerow([user_id, email, age, status])

print("Done! You now have a dirty 'data.csv' to test.")