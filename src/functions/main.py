def sum_two_ints(a:int, b:int) -> int: # This specifies a,b are ints and return is int.
    """
    Returns the sum of two input integers.
    
    Parameters:
     - a (int)
     - b (int)
    """

    return a + b # this is the output of a function


# functions can return more than one value
def double_and_duplicate(x: float) -> tuple[float, float]:
    """
    Double the input and return two copies of it.

    Paremeters:
    - x (float)

    Returns:
    Two copies of 2*x
    """
    return 2*x, 2*x # Can return a tuple of two outputs

def add_one(k:int) -> int:
    """
    Add one to the input variable and return results.

    Parameters:
     - k (int)

     Returns:
     int: k+1
    """
    # When you see variable assignment, the left side of the equation is a variable
    # everthing on the right side involves values
    k = k+1

    return k
    # k has served its purpose and k no longer holds a value


def main():
    """
    Special function that takes no inputs, produces no ouptuts, but that constitutes the runnable componenet of our program.
    """
    print("functions")

    x = 3
    n = sum_two_ints(x, 4)
    print("The sum is:", n)

    print(sum_two_ints(-2.1, 4.78))
        # type hints are just hints. You can still maybe do things that you might not intend due to Python's hyper-flexibility

    print(double_and_duplicate(2.7))

    # let's call add_one(17)
    m = 17
    print(add_one(m))
    print(m)

    # With basic types (str, int, float, etc.) Python uses "pass by values".
    # When a variable is passed into a function as a parameter, a copy is created.
    # "Pass by reference" means that when you pass a variable into a function, you can change it.
    # Python does use pass by reference for some things
    # All of this is not technically correct, but it is close enough for now.




# run what is inside def main():
if __name__ == "__main__":
    main()

