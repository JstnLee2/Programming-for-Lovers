"""
TrivialGCD(a, b)
 d <-- 1
 m <-- Min2(a, b)
 for every integer p between 1 and m 
    if p is a divisor of both a and b
        d <-- p
 return d

 EuclidGCD(a, b)
    while a != b
        if a > b
            a <-- a - b
        else 
            b <-- b - a
    return a
"""
# GCD(50, 375) = GCD(50, 375%50) = GCD(50, 25) = GCD(25, 25) = 25

import time

def main():
    """
    Special function that takes no inputs, produces no ouptuts, but that constitutes the runnable componenet of our program.
    """
    print("Studying GCD Algorithms.")
    
    print(f"trivial_gcd is {trivial_gcd(63,42)}")
    print(f"euclid_gcd is {euclid_gcd(63,42)}")
    print(f"faster_euclid_gcd is {faster_euclid_gcd(63,42)}")
    
    x = 3259080002
    y = 201640000

    # time the trivial approach
    start = time.time() # starts the stopwatch
    trivial_gcd(x, y)
    
    elapsed_trivial = time.time() - start # stops the stopwatch

    # print the time in a pretty way
    print(f"trivial_gcd took {elapsed_trivial:.6f} seconds.")
    
    start = time.time()
    euclid_gcd(x,y)
    elapsed_euclid = time.time() - start
    
    print(f"euclid_gcd took {elapsed_euclid:.10f} seconds.")

    # the speedup provided by an algorithm 1 compared to algorithm 2 is the ratio of the runtime of algorithm2 to algorithm 1.
    # e.g., if algorithm 2 takes 8 seconds and algorithm 1 takes 2 seconds, the speedup is 4x
    speedup = elapsed_trivial/elapsed_euclid
    print(f"Speedup: {speedup:.2f}x faster")

    start = time.time()
    faster_euclid_gcd(x,y)
    elapsed_faster_euclid = time.time() - start 

    print(f"faster_euclid_gcd took {elapsed_faster_euclid:.10f} seconds.")

    speedup = elapsed_euclid/elapsed_faster_euclid
    print(f"Speedup: faster_euclid is {speedup:.2f}x faster than euclid_gcd.")    

def faster_euclid_gcd(a:int, b:int) -> int:
    """
    Returns the GCD of two integers using a Euclid's algorithm that tries every possible divisor of a and b.

    Parameters:
    - a (int)
    - b (int)

    Returns:
    int: GCD of a and b
    """
    if a < 0:
        a = -a

    if b < 0:
        b = -b
    print(f"faster_euclid_gcd: a is {a}")
    print(f"faster_euclid_gcd: b is {b}")

    while a != 0 and b != 0:
        if a > b:
            a = a % b
        else:
            b = b % a
    
    # if we make it here a or b is 0
    if a == 0:
        print(f"faster_euclid_gcd: {b}")
        return b
        
    if b == 0:
        print(f"faster_euclid_gcd: {a}")
        return a
    
    



def euclid_gcd(a:int, b:int) -> int:
    """
    Returns the GCD of two integers using a Euclid's algorithm that tries every possible divisor of a and b.

    Parameters:
    - a (int)
    - b (int)

    Returns:
    int: GCD of a and b
    """
    if a < 0:
        a = -a

    if b < 0:
        b = -b

    if a == 0:
        return b
    if b == 0:
        return a

    if a < 0 or b < 0:
        raise ValueError("Error: negative input was given to the function trivial_gcd()")
    
    print(f"euclid_gcd: a is {a}")
    print(f"euclid_gcd: b is {b}")

    # critical fact: GCD(a, b) = GCD(a-b, b) when a > b
    # GCD(63,42) = GCD(21,42) = GCD(21,21) = GCD = 21
    
    while a != b:
        if a > b:
            a -= b
            
        else:
            # know that b > a
            b -= a
        # we know a == b

    print(f"euclid_gcd: {a}")
    return a



def trivial_gcd(a:int, b:int) -> int:
    """
    Returns the GCD of two integers using a trivial algorithm that tries every possible divisor of a and b.

    Parameters:
    - a (int)
    - b (int)

    Returns:
    int: GCD of a and b
    """

    if a < 0:
        a = -a

    if b < 0:
        b = -b

    if a == 0:
        return b
    if b == 0:
        return a
    
    if a < 0 or b < 0:
        raise ValueError("Error: negative input was given to the function trivial_gcd()")
    print(f"trivial_gcd: a is {a}")
    print(f"trivial_gcd: b is {b}")
    d = 1
    m = min(a, b)
    # try every possible candidate divisor up to and including m, and update d every time we find a divisor

    for p in range(2, m+1):
        # if p is a divisor of both, then d = p

        if a % p == 0 and b % p == 0: # divisor of a and b
            d = p
            # if the first statement in an and if False, then the whole thing is immediately False and the second conditions isn't even read

    print(f"trivial_gcd = {d}")
    return d



if __name__ == "__main__":
    main()