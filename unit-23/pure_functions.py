
# Demonstrating Pure and Impure Functions

# 1. Pure function
# This function calculates the final price without changing
# any variable outside the function.

def pure_discount(price, discount):
    final_price = price - (price * discount / 100)
    return final_price


# 2. Impure function
# This global variable keeps track of all discounts given.

total_discounts_given = 0

def impure_discount(price, discount):
    global total_discounts_given

    discount_amount = price * discount / 100
    total_discounts_given += discount_amount

    final_price = price - discount_amount
    return final_price


# Calling the pure function several times
print("PURE FUNCTION RESULTS")

print("First purchase:", pure_discount(10000, 10))
print("Second purchase:", pure_discount(20000, 20))
print("Third purchase:", pure_discount(15000, 5))


# Calling the impure function several times
print("\nIMPURE FUNCTION RESULTS")

print("First purchase:", impure_discount(10000, 10))
print("Second purchase:", impure_discount(20000, 20))
print("Third purchase:", impure_discount(15000, 5))

print("Total discounts given:", total_discounts_given)


# Difference observed:
# The pure function calculates and returns the final price
# without changing anything outside itself.
# The impure function also updates the global running total
# every time it is called.

