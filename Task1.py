#Test login Api
#rules:
#1.username can't be empty
#2.password can't be empty
#3.username must be admin
#password must be admin@12

#test cases design:
#TC001/admin/admin@123/login successful
#TC002/empty/admin@123/username cannot empty 
#TC003/admin/empty/password cannot empty
#TC004/admin/admin@123/invalid credentials
#TC005/adnf/user@123/invalid credentials



class InvalidCredentialsError(Exception):
    pass
class EmptypasswordError(Exception):
    pass
class EmptyUsernameError(Exception):
    pass


def login(username, password):
    if not username:
      raise EmptyUsernameError("Username cannot be empty.")
    if not password:
        raise EmptypasswordError("Password cannot be empty.")  

    if username != "admin" or password != "admin@12":
        raise InvalidCredentialsError("Invalid credentials: Username or password is incorrect.")

    print("Login successful!")

    try:
        login("admin", "admin@12")  # TC001
    except EmptyUsernameError as e:
            print("Error:", e)
    except EmptypasswordError as e:
            print("Error:", e)
    except InvalidCredentialsError as e:
            print("Error:", e)
    finally:
        print("Test completed.")
        