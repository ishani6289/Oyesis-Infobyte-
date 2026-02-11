def check_password(password):
    lower=digit=special=False
    for ch in password:
        if ch.islower():
            lower=True
        elif ch.isdigit():
            digit=True
        elif not ch.isalnum():
            special=True
    if lower and digit and special:
        return True
    else:
        return False
#Input user details
name=input("Enter your Name: ")
surname=input("Enter your Surname: ")
#create username
username=name+" "+surname
print("Your username is:",username)
login_username=input("Enter username to login: ")
login_password=input("Enter password: ")
print("Confirm Password:",login_password)
#Username check
if login_username!=username:
    print("Login Failed: Incorrect username")
#Password check
elif not check_password(login_password):
    print("Login Failed:Password must contain:")
    print("-Small letter")
    print("-Number")
    print("-Special character")
else:
    print("Login Successful!")
