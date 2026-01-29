def main():
    """
    Special function that takes no inputs, produces no ouptuts, but that constitutes the runnable componenet of our program.
    """
    print("While loops in Python.")

    n = 5
    m = factorial(n)
    print(m)

    print("0! is", factorial(0))
    # print("-100! is", factorial(-100))

    print(sum_first_n_integers(1000))

def euclid_gcd(a: int, b: int) -> int:
    """
    input: two integers
    output: their Greatest Common Denominator
    approach: for as long as a != b, subtract smaller from larger: when they are equal return one
    
    """


def sum_first_n_integers(n: int) -> int:
    """
    Sums the first n positive integers.

    Parameters:
    -n (int)

    Returns:
    int: Sum of the first n Positive integers.

    Raises Error if n < 0.
    """
    p = 0   # total sum of integers up to n

    i = 1   # counter variable
    if n <= 0:
        raise ValueError("Error: Value given is less than or equal to 0 in sum_first_n_integers().")
    
    while i <= n: # i is counting up to n
        p += i # adding i to the total sum
        i += 1  # adding 1 to i, counting up to n
    # when i is > n the loop breaks

    # also: s *= i, s /= i, s -= i

    # n = (n+1)*(n/2)

    return p



def factorial(n: int) -> int:
    """
    Produces n! = n * (n - 1) * ... (2) * 1

    Parameters:
    - n (int)

    Return:
    int: n!

    Raises an error if n is negative.
    """

    p = 1 # think of p as the container that will represent my growing product

    i = 1 # this is a counter

    if n < 0:
        # handle the negative input with an error
        raise ValueError("Error: Negative input given to factorial().")

    while i <= n:
        p = p * i # left side: variable, right side: value
        i += 1      # updates the counter

    # we are here when 
    return p

if __name__ == "__main__":
    main()