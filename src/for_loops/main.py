import random

def main():
    print("For loops in python.")
    print(another_factorial(10))

    print(pittsburgh_january())

    print(f"The sum of even numbers is: {sum_even(10)}")

    print(say_hi_five_times())

# General rule: use a for loop any time you can
# Use a while loop when you're waiting on a condition
# (e.g., user input, randomness, conditionals, etc.)
# range(a,b) in python represents the integers between a and b-1, inclusively

# range has a third parameter, which is a "step size", that allows us to jump the variable by this amount each time through the loop
# for i in range(n, 0, -1). Range from n down to 0 in steps of -1

def say_hi_five_times():
    for _ in range(5): # Range always doesn't include the top of the range, unless you don't include the minimum.
        print("Hello, World!")

def sum_even(k: int) -> int:
    """
    Sums all the even positive integers up to and (possibly including) k.

    Parameters:
    -k: int

    Returns:
    - int: sum of the even positive integers up to k.
    """
    if k == 0:
        raise ValueError("Error: Negative k given to function sum_even()")
    elif k % 2 > 0:
        raise ValueError("Error: Odd number k given to function sum_even().")
    else:
        sum = 0

        for i in range(0, k+1, 2):
            sum += i
        
        return sum
def pittsburgh_january():
    """
    Simulates Pittsburgh winter.
    Each day has an 80% chance of snow.
    The loop continues until it stops snowing and I move to Florida.
    """
    day = 1 # date
    dream = True

    while dream:
        # generate a random number between 0 and 1
        x = random.random()
        if x < 0.8:
            print("It is January", day, "and it is snowing.")
            print("Continue to dream of Tampa")
            day += 1
        else:
            # it didn't snow
            dream = False
            print("Finally, no snow. Headed to Tampa.")
    return






def another_factorial(n: int) -> int:
    """
    Produces n! = n * (n - 1) * ... (2) * 1

    Parameters:
    - n (int)

    Return:
    int: n!

    Raises an error if n is negative.
    """
    p = 1 #growing product

    #for every integer i between 1 and n, p = p*1
    # range(a,b) in python represents the integers between a and b-1, inclusively
    # for is better
    for i in range(1,n+1): 
        p *= i
    
    return p



if __name__ == "__main__":
    main()