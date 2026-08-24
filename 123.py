import time


# Timing Decorator
def timing_decorator(func):

    def wrapper():

        start_time = time.time()

        func()

        end_time = time.time()

        print("Execution Time:",
              end_time - start_time,
              "seconds")

    return wrapper


# Authorization Decorator
def authorization(required_role):

    def decorator(func):

        def wrapper(user_role):

            if user_role == required_role:
                print("Authorization successful")
                func(user_role)
            else:
                print("Access Denied")

        return wrapper

    return decorator


# Timing Example
@timing_decorator
def calculate():

    total = 0

    for i in range(1000000):
        total += i

    print("Calculation completed")


# Authorization Example
@authorization("admin")
def delete_user(user_role):

    print("User deleted successfully")


# Function Calls

print("---- Timing Decorator ----")
calculate()

print("\n---- Authorization Decorator ----")
delete_user("admin")
delete_user("student")