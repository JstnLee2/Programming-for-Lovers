import math
import time
import matplotlib.pyplot as pyplot


"""
Pseudocode below.

TrivialPrimeFinder(n):
    primeBooleans = array of n+1 false boolean variables
    for every integer p from 2 to n
        if IsPrime(p) is true
            primeBooleans[p] = true

    return primeBooleans

IsPrime(p)
    if p < 2
        return False
    for every integer k between 2 and sqrt(p)
        if k is a divisor of p
            return False

    return true

SieveOfEratosthenes(n)
    primeBooleans = array of n+1 true boolean variables
    primeBooleans[0] = false
    primeBooleans[1] = false
    for every integer p between 2 and sqrt(n)
        if primeBooleans[p] = true
            primeBooleans = CrossOffMultiples
            (primeBooleans, p)
    return primeBooleans

CrossOffMultiples(primeBooleans, p)
    n = length(primeBooleans) - 1
    for every multiple k of p (from 2p to n)
        primeBooleans[k] = false
    return primeBooleans

"""


def main():
    """
    Special function that takes no inputs, produces no ouptuts, but that constitutes the runnable componenet of our program.
    """
    print("Prime finding.")

    n = 11
    prime_booleans = trivial_prime_finder(n)
    print(f"Prime booleanse is, {prime_booleans}")
    print(sieve_of_eratosthenes(n))

    # q = 100000

    # start_1 = time.time() # start the time for trivial_prime_finder()
    # trivial_prime_finder(q)
    # elapsed_time_trivial_prime_finder = time.time() - start_1   # end time

    # print(f"Trivial_prime_finder took {elapsed_time_trivial_prime_finder:.6f} seconds.")

    # start_2 = time.time() # start the time for trivial_prime_finder()
    # sieve_of_eratosthenes(q)
    # elapsed_sieve_of_eratosthenes = time.time() - start_2   # end time

    # print(f"Sieve_of_eratosthenes took {elapsed_sieve_of_eratosthenes:.7f} seconds.")

    # # Speedup of trivial_prime_finder/sieve_of_eratosthenes
    # speedup = elapsed_time_trivial_prime_finder / elapsed_sieve_of_eratosthenes
    # print(f"Speedup: sieve_of_eratosthenes is {speedup}x faster")

    prime_list = list_primes(23)
    print(prime_list)
    print(f"There are {len(prime_list)} prime numbers.")

    # There are infinite numbers of prime, it's proven
    # Is there a formula that can count the # of primes up to n?

    # Let's plot the number of primes up to n. x-axis = n  y-axis = how many primes below n
    print(prime_count_array(2300))

    n = 100000000
    step = 100

    plot_primes(n, step)



def plot_primes(n: int, step: int):
    """
    Plot the number of prime numbers as a line graph. Where (x,y) corresponds to x = integer k, y = # of primes encountered up to and including k, where we skip every step x-values for some step parameter.

    Parameters:
    - n (int)
    - step (int)

    Output:
    (nothing, produces plot)
    
    """
    

    # Remove negative inputs
    if n < 0 or step < 1:
        raise ValueError("Error: check n and step in plot_primes.")
    
    # function for number of primes up to and including k is called pi(k)
    pi = prime_count_array(n)

    # make lists of x and y values
    x_values = []

    # x_values are all the values of k, where we increase by step size each time
    for x in range(2, n+1, step):
        x_values.append(x)



    # make list of y values
    y_values = []

    # for a given x, the y-value is pi(x), the number of primes that I have encountered thus far.
    for x in x_values:
        y_values.append(pi[x])

    # let's have another collection of y_values corresponding to n/long(n)

    y_values_approx = []

    for x in x_values:
        y_values_approx.append(x/math.log(x))


    # Now, plot
    pyplot.figure(figsize=(9,6)) # width and height is inches

    pyplot.plot(x_values, y_values, label=r"pi(n), prime count")

    # add a plot for the n/log(n) function
    pyplot.plot(x_values, y_values_approx, linestyle="--", label="n/log(n)")

    pyplot.title("Prime Counting Function pi(n), n/log(n)")

    pyplot.xlabel("n")

    pyplot.ylabel("pi(n)")

    pyplot.legend()
    pyplot.tight_layout() # ensure that automatically resized

    pyplot.show()   # we are ready to show the plot

    # pi(n) is very similar to n/log(n) == natural logarithm











def prime_count_array(n: int) -> list[int]:
    """
    Produces a list storing the number of primes encountered up to a given integer.

    Parameters:
    - n: int

    Output:
    list[int]: list having length n+1 whose k-th element is equal to the number of primes less than or equal to k.
    """

    if n < 0:
        raise ValueError("Error: negative interger give. prime_count_array.")

    # first, get all the prime values as True or False
    prime_numbers = sieve_of_eratosthenes(n)

    # next, let's make the list that we care about
    result = [0] * (n+1)

    # we need to keep track of how many primes we have encountered up to a point in time
    prime_counter = 0

    # range over prime_numbers
    for i, is_prime in enumerate(prime_numbers):
        if is_prime:
            prime_counter += 1
        # set the current value of my list equal to number of primes encountered thus far
        result[i] = prime_counter
    return result

    
def list_primes(n: int) -> list[int]:
    """
    Returns a list of all Primes up to and possibly including n.

    Parameters:
    - n (int)

    Outputs:
    list[int]: List of all prime numbers up to and possibly including n.
    """
    if n < 0:
        raise ValueError("Error: n is less than 0 in list_primes.")
    
    # I don't know how big the list is going to be. That's okay.
    prime_list = []

    # we already have code to find the primes
    prime_booleans = sieve_of_eratosthenes(n)

    # range through the list and find True
    for p, is_prime in enumerate(prime_booleans):
        if is_prime:
            prime_list.append(p)



    return prime_list




def sieve_of_eratosthenes(n: int) -> list[bool]:
    
    """
    Finds all prime numbers up to and possible including n.

    Parameters:
    -n (int)

    Output:
    list[bool]: the element at index p will be True if p is prime and False if it is not prime.
    (i.e., prime_booleans[p] = True if p is prime)

    """
    if n < 0:
        raise ValueError("Error: negative integer given. trivial_prime_finder")
        
    prime_booleans = [True] *(n+1)

    # 0 and 1 are definitely not prime
    prime_booleans[0] = False
    prime_booleans[1] = False

    for p in range(2, math.isqrt(n)+1):
        # cross off the multiples of p as composite
        if prime_booleans[p]: # think of this as a the gray value in the table
            # cross off multiples of p
            prime_booleans = cross_off_multiples(prime_booleans, p)


    return prime_booleans

def cross_off_multiples(prime_booleans: list[bool], p: int) -> list[bool]:
    """
    Crosses off all the multiples of a given integer in a table holding the primeality of integers between 0 and n+1

    Paremeters:
    - prime_booleans (list[bool])
    - p (int)

    Output:
    list[bool]: updated corresponding to setting prime_booleans[k] = False for every integer k that is a multiple of p
    """

    if p < 2:
        raise ValueError("Error: value of p is too small in cross_off_multiples.")
    
    if len(prime_booleans) < p:
        raise ValueError("Error: length of prime_booleans is too short in cross_off_multiples.")
    
    n = len(prime_booleans)-1
    # range over all indeces of prime_booleans that are multiples of p and "cross them off" -> set them to false.
    for k in range(2*p, n+1, p):
        # is it the case that k is a multiple of p?
        # that is, p is a divisor of k
        prime_booleans[k] = False
    # all multiples of p have been identified and crossed off.
    return prime_booleans

def trivial_prime_finder(n: int) ->  list[bool]:

    """
    Finds all prime numbers up to and possible including n.

    Parameters:
    -n (int)

    Output:
    list[bool]: the element at index p will be True if p is prime and False if it is not prime.
    (i.e., prime_booleans[p] = True if p is prime)

    """

    if n < 0:
        raise ValueError("Error: negative integer given. trivial_prime_finder")

    prime_booleans = [False]*(n+1)

    # we know 0 and 1 are not prime
    # is it the case that p is prime?
    for p in range(2, n+1):
        prime_booleans[p] = is_prime(p)

    return prime_booleans

def is_prime(p: int) -> bool:
    """
    Returns True if input integer is prime and False otherwise.

    Paremeters:
    -p (int)

    Output:
    bool: True if p is prime and False otherwise.
    """

    if p < 0:
        raise ValueError("Error: negative integer given. trivial_prime_finder") 

    # easy cases: p = 0, 1 (False)

    if p < 2:
        return False
    
    # we need to check every possible candidate divisor of p

    for k in range(2, math.isqrt(p)+1): # isqrt converts it to an integer already.
        # is k a divisor of p?
        if p%k == 0:
            # yes, divisor of p
            return False # p is not prime
        
    return True # all checks have been made to find the divisor, only remaining is that it IS prime.



if __name__ == "__main__":
    main()