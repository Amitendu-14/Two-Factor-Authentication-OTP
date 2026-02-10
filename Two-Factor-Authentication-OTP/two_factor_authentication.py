import random
import time

otp = random.randint(100000, 999999)

expiry_time = time.time() + 60

attempts = 3

print("Your OTP is:", otp)
print("OTP is valid for 60 seconds.\n")

while attempts > 0:
    user_otp = input("Enter OTP: ")

    if time.time() > expiry_time:
        print("OTP expired. Please try again.")
        break

    if user_otp == str(otp):
        print("Authentication successful. Access granted.")
        break
    else:
        attempts -= 1
        print("Incorrect OTP. Attempts left:", attempts)

if attempts == 0:
    print("Authentication failed. Access denied.")
