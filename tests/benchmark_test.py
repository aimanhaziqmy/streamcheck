from streamcheck import StreamValidator

# 1. Define your rules
# Real-world scenario: Validating a user upload before processing
def is_valid_email(val):
    return "@" in val and "." in val

def is_positive_id(val):
    return val.isdigit() and int(val) > 0

schema = {
    "user_id": is_positive_id,
    "email": is_valid_email
}

# 2. Initialize
validator = StreamValidator(schema, delimiter=",")

# 3. Run validation
# (Make sure 'data.csv' exists or change the path)
print("Starting validation...")
error_count = 0

for error in validator.validate("data.csv"):
    print(f"FAILED: Row {error['row']} - {error['column']}: {error['value']}")
    error_count += 1
    
    # Circuit Breaker: Stop if too many errors are found
    if error_count > 100:
        print("Too many errors. Aborting job.")
        break

if error_count == 0:
    print("File is clean! Proceeding to ingestion...")
    # execute_ingestion()