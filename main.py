from pyscript import display, document

#checks if the username and password are valid
def validate_signin(e):
    username = document.getElementById("username").value
    username_length = len(username)

    
    if username_length < 7:
        display(f"Username is short. Add atleast {7 - username_length} more characters to proceed.")
   

    password = document.getElementById("password").value
    password_length = len(password)


    if password_length < 10:
        display(f"Password is short. Add atleast {10 - password_length} more characters to proceed.")
    elif password.isalpha():
        display("Password must contain atleast 1 number.")
    elif password.isdigit():
        display("Password must contain atleast 1 letter.")  
    else:
        display("Account created successfully!")
        

