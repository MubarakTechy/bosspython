from email_validator import validate_email, EmailNotValidError

email = input("Please enter your email address: ")

try:
  emailinfo = validate_email(email, check_deliverability=False)
  email = emailinfo.normalized
  print(f"Valid email address: {email}\n")
  
except EmailNotValidError as e:
  print(str(e))
