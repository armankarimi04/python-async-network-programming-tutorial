try:
    # code that might raise exceptions
    print("Some code")
except ZeroDivisionError:
    print("Division by zero error")
except TypeError:
    print("Invalid type")
except Exception:
    print("Unexpected error")
else:
    # code to run if no exception occurrs
    print("no exception was raised")
finally:
    # always run regardless of whether an exception was raised
    print("Shutting down.")
    

# Raising exceptions
def check_age(age: int):
    if age < 0:
        raise ValueError("Age cannot be negative")
    
