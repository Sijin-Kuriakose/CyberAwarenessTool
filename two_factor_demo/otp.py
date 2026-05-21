import random

def generate_otp():
    return random.randint(100000, 999999)

if __name__ == "__main__":
    otp = generate_otp()
    print(f"Generated OTP: {otp}")
