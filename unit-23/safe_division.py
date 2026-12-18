
# Safe Division Using Guard Clauses

def safe_divide(a, b):
    # Guard clause: check if the divisor is zero
    if b == 0:
        return None, "Error: Division by zero is not allowed."

    # Perform division if the divisor is not zero
    result = a / b
    return result, None


# Valid division example
result, error = safe_divide(20, 5)

if error:
    print("Valid case failed:", error)
else:
    print("Valid case: 20 / 5 =", result)


# Invalid division example
result, error = safe_divide(20, 0)

if error:
    print("Invalid case:", error)
else:
    print("Invalid case result:", result)

