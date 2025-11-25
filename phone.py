#write a python script that keep asking user for there phone number start with +0 follow by 7 or 8  and third 1 and number must be 11 digits number..
import re

def get_phone_number():
    pattern = r'^\+0[78]1\d{8}$'
    
    while True:
        phone = input("Enter phone number starting with +0, then 7 or 8, then 1 (11 digits total):\n").strip()
        
        if re.match(pattern, phone):
            print("Valid phone number!",phone )
            break
        else:
            print("Invalid phone number format. Try again.\n")

get_phone_number()
