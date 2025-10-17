def least_common_multiple(a: int, b: int) -> int:
    try:
        result = abs(a * b) // greatest_common_divisor(a, b)
    except ValueError as e:
        print(e)
        return None
    return result


def greatest_common_divisor(a: int, b: int) -> int:
    if a == 0 and b == 0:   # GCD(0, 0) is undefined
        raise ValueError("GCD is not defined for both numbers being zero.")
    elif a < 0 or b < 0:    # GCD is typically defined for non-negative integers
        raise ValueError("GCD is not defined for negative integers.")
    elif a == 0:    # GCD(0, b) = b
        return b
    elif b == 0:    # GCD(a, 0) = a
        return a
    elif a == b:   # GCD(a, a) = a
        return a
    else:
        while a != b:
            if a > b:
                a -= b
            else:
                b -= a
        return a


if __name__ == "__main__":
    try:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
    except ValueError:
        print("Invalid input. Please enter integers.")
        exit(1)
    print(f"Least common multiple: {least_common_multiple(a, b)}")