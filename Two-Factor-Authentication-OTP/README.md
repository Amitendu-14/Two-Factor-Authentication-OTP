# Two-Factor Authentication System using OTP

A Python-based cybersecurity project that implements OTP-based two-factor authentication to enhance user login security.

## Project Description
Two-factor authentication (2FA) adds an extra layer of security by requiring a second verification step in addition to a password.  
This project simulates an OTP-based authentication system commonly used in banking and secure applications.

## How It Works
- The system generates a random 6-digit OTP
- The OTP is valid for a limited time (60 seconds)
- The user must enter the correct OTP within the allowed time
- A limited number of attempts is enforced
- Access is granted only if the OTP is correct and valid

## Technologies Used
- Python 3
- Random module
- Time module

## How to Run the Project
1. Open Terminal
2. Navigate to the project directory:
   ```bash
   cd Desktop/Two-Factor-Authentication-OTP
