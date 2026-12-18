
# Demonstrating Local and Global Scope in Python

# 1. Local variable
# This variable is created inside the function.
# It can only be accessed inside that function.

def show_local():
    name = "Ogonna"
    print("Local variable:", name)


# 2. Global variable
# This variable is created outside the function.
# The function can read it without using the global keyword.

country = "Nigeria"

def show_global():
    print("Global variable:", country)


# 3. Modifying a global variable
# The global keyword allows us to modify the global counter.
# Each time the function runs, the counter increases by 1.

counter = 0

def increase_counter():
    global counter
    counter += 1
    print("Counter:", counter)


# Calling the functions
show_local()
show_global()

increase_counter()
increase_counter()
increase_counter()

