


def authorization(required_role):
    def decorator(func):
        def wrapper(user_role):
         start_time = time.time()

            if user_role==required_role:
                print("Authorization successful")
                func(user_role)
            else:
                print("Access Denied")
        return wrapper
    return decorator 



    
    

@authorization("admin")
def delete_user(user_role):
 print("User deleted successfully")



delete_user("admin")
delete_user("student")