def triangle_validator(a, b, c):
    """
    Validates whether three sides a, b, and c can form a triangle.
    Returns True if valid, otherwise False.
    """
    if a + b > c and a + c > b and b + c > a:
        return True
    else:
        return False


def main():
    print("Enter three sides of a triangle:")
    a = float(input("Side A: "))
    b = float(input("Side B: "))
    c = float(input("Side C: "))

    if triangle_validator(a, b, c):
        print("The given sides form a valid triangle.")
    else:
        print("The given sides do not form a valid triangle.")


# Run the program
if __name__ == "__main__":
    main()