def main():
    """
    Special function that takes no inputs, produces no ouptuts, but that constitutes the runnable componenet of our program.
    """
    print("Arrays in Python (tuples and lists).")
    # tuples are useful if we know the values in advance

    primes = (2, 3, 5, 9, 11)
    print(primes)

    # tuples are immutable
    # oh no, 0 is not prime
    # tuples are 0 - indexed
    # primes[3] = 7 # this will not work because you can't change individual elements of a tuple

    # most of the time, we will use lists in python
    empty_list = [] # or = list()

    # sometimes, I just want a bunch of values
    n = 6 
    a = [0]*6 # [0, 0, 0, 0, 0, 0]\

    # let's make a small list
    # it can eve have different ypes
    mixed_list = [1, 3.14, -42, "Python sucks", True]

    print(empty_list)
    print(a)
    print(mixed_list)

    # lists used 0-based indexing (indeces range from 0 to n-1, where n is the length of the list)

    a[0] = -8 # initial element

    i = 3
    k = 4
    a[2*i-4] = (k//2)**4 + 1  #a[2] = 17

    # len(a) gives number of elements in list a

    # how do I set the final element of a list

    # element range from 0 to len(a) - 1
    a[len(a)-1] = 43
    
    #or negative indexing

    a[-1] = 43 # last element
    # a[-2] is the penultimate element, etc.
    # a[-len(a)]: first element of a

    print("a is now", a)

    # what happens if you give Python something weird
    #a[len(a)] = 7
    # indices outside the range from -len(a) to len(a)-1 produce IndexErrors

    n = 10
    print(f"Factorials up to {n}, are {factorial_array(n)}")

    c = [3, 2, 1]
    print(min_integer_array(c))

    print("Minimum of 3, 4 and -7 is", min_integers(3, 4, -7))

    c = [0] * 6
    change_first_element(c)

    print(c)

# integers, strings, floats are pass by value (copy is created when they go into a function)
# lists are not pass by value, they are pass by reference (changed in the function)

def change_first_element(a: list[int]):

    if len(a) == 0:
        raise ValueError
    
    a[0] = 1

    


# min() in Python can take an arbitrary number of inputs
# *numbers indicates we can take an arbitrary number of inputs
def min_integers(*numbers):
    # numbers : tuple
    m = min_integer_array(list(numbers))

    return m

def min_integer_array(a: list[int]) -> int:


    if len(a) == 0:
        raise ValueError("Error: empty list for min_integer_array")
    
    m = a[0] # stores our minimum

    for val in a:
        # is the current value better than what I already have?
        if val < m:
            # update m
            m = val
    return m
        

def factorial_array(n:int) -> list[int]:
    """
    Produces a list of all factorials from 0! to n!

    Parameters:
    -n (int)

    Returns:
    list[int]: A list of length n+1 where the k-th element is k!
    """
    if n < 0:
        raise ValueError("Error: negative input given.")

    fact = [0]*(n+1) # careful for negative indexing as it will mess up the lists.

    fact[0] = 1
    
    # range through and set k! = k*(k-1)!
    for k in range(1, n+1):
        fact[k] = fact[k-1]*k
    

    return fact

if __name__ == "__main__":
    main()