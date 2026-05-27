import random
import string
# collect user preferences
# lengh
# contain uppercase
# contain special
# contain digits
def generate_password():
    length = int(input("Enter the desired lenght: ").strip())
    include_uppercase = input("include_uppercase letter? (yes/no): ").strip().lower()
    include_special= input("include_special characters? (yes/no): ").strip().lower()
    include_digits = input("include_digits: ").strip().lower()

# create all available characters
    if length < 4:
        print("Password lenght must be at least 4 characters")
        return
    lower = string.ascii_lowercase
    uppercase = string.ascii_uppercase if include_uppercase == "yes" else ""
    special = string.punctuation if include_special == "yes" else ""
    digits = string.digits if include_digits == "yes" else ""
    all_characters = lower + uppercase + special + digits

# randomly pick characters up to the length
    required_character = []
    if include_uppercase == "yes":
        required_character.append(random.choice(uppercase))
    if include_special == "yes":
        required_character.append(random.choice(special))
    if include_digits == "yes":
        required_character.append(random.choice(digits))

# ensure we have at least one of each character type
    remaining_length = length - len(required_character)
    password = required_character
# ensure length is valid
    for _ in range(remaining_length):
        characeter = random.choice(all_characters)
        password.append(characeter)

    random.shuffle(password)

    str_password = "".join(password)
    return str_password


   
password = generate_password()
print( "Generated password: " + password)

