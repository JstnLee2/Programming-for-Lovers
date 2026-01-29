

def main():
    """
    Special function that takes no inputs, produces no ouptuts, but that constitutes the runnable componenet of our program.
    """
    print("Conditionals in Python.")

    print("The minimum of 3 and 4 is", min2(3,4))
    print(which_is_greater(3,5))
    print(which_is_greater(42,42))
    print(which_is_greater(-2, -7))


    print("Same sign checks.")
    print(same_sign(3,5))
    print(same_sign(-2,0))
    print(same_sign(-23,17))

# != : not equal to

def same_sign(x:int, y:int) -> bool:
    """
    Returns True if two input integers have the same sign and False otherwise.

    Parameters:
    -x (int)
    -y (int)

    Returns:
    bool: True if x and y have the same sign and (zero has the same sign as all integers).
    """

    # 0 has the same sign as both positive and negative numbers
    # three cases:
    # 1. both positive (x * y >= 0, True)
    # 2. both negative (x * y <= 0, True)
    # 3. opposite signs(x * y <= 0, False)
    """
    if x * y >= 0:
        return True
    # if I make it here then we know x and y do not have the same sign
    return False
    """
    # or 

    return x*y >=0

def min2(a: int, b: int) -> int:
    """
    Takes two integers and returns their minimum.

    parameters:
    -a (int)
    -b (int)

    Returns:
    int: minimum of a and b
    """
    if a < b: # checks if a is smaller than b
        return a # a is smaller than b
    else:
        return b
   
def which_is_greater(x:int, y:int) -> int:
    """
    Takes two integers as input and returns 1 if the first one is larger, 0 if they're equal, and -1 if the second one is larger.

    paremeters:
    -x (int)
    -y (int)

    Returns: (int)
    1 if x is larger than y
    0 if x = y
    -1 if y is larger than x
    """
    if x == y:
        return 0
    elif x > y:
        return 1
    else:        # we know that x is less than y
        return -1



if __name__ == "__main__":
    main()
