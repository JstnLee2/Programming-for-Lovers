def main():
    """
    Special function that takes no inputs, produces no ouptuts, but that constitutes the runnable componenet of our program.
    """
    print("Strings.")

    s = "Hi "
    t = 'Lovers'
    # Concatenation glues together strings
    u = s + t

    print(u)
    # multiplication with strings is repeated concatenation
    print(s*3)

    # Strings are (kinda) tuples of symbols
    # so we can access individual elements of a string

    print( "The first symbol of u is", u[0])

    print("Final symbol of u is", u[len(u)-1])

    if t[2] == "v":
        print("The symbol at position 2 of t is v.")
    
    # strings, like tuples, are immutable
    # t[2] = "s" this is not allowed, I can't change individual letters

    # I can change the entire string
    s = "Yo"
    print(s)

    s += "-Yo"
    s += " Ma"
    print(s)

    dna = "ACCGAT"
    print(f"input is: {dna}")
    print(f"Complement is: {complement(dna)}")
    print(f"Reverse is: {reverse(dna)}")
    print(f"Reverse Complement is {reverse_complement(dna)}")


def reverse(s: str) -> str:
    """
    Reverses the symbols in an input string.

    Parameters:
    -s (str)

    Returns:
    str: The reverse of s.
    """
    # # My attempt:
    # s2 = "" # starting an empty string that will build the reversed string, eventually being returned.
    # for i, val in enumerate(s): # range through the length of the string (s).
    #     s2 += s[-(i+1)]         # building the string from the end (-) using i+1 as the index.
    # return s2

    # The above code builds the string, using more memory.
    # Below, the code saves the character into a list, which doesn't recreate the string everytime you add a new character.
    characters = []

    n = len(s)
    for i in range(n):
        characters.append(s[n-1-i])

    # now we need to convert this list to a string, combines all the characters into a string.
    return "".join(characters)


    


def reverse_complement(dna: str) -> str:
    """
    Produces the reverse complement of a DNA string (A, C, G, and T symbols only), meaning the string corresponding to a complementary strand.

    Parameters:
    -dna: str

    Output:
    str: reverse complement of the input string.
    """
    # dna = complement(dna) # complement of "AGTC" is "TCAG"
    # dna = reverse(dna) # reverse the symbols in string
    
    return reverse(complement(dna)) # a way to combine both complement and reverse functions into 1 without needing to "update" dna each time.

def complement(dna: str) -> str:
    """
    Finds the complementary strand of a given DNA string (without reversing).

    Parameters:
    -dna: str

    Output:
    str: the string whose i-th symbol is the complementary nucleotide of the i-th symbol of the input string. (A-T, C-G, T-A, G-C)
    """
    # we will use a match statement
    dna2 = ""
    # range over the string and take the complement at each position
    for symbol in dna:
        # what is the current symbol in my string?
        match symbol:
            case "A":
                dna2 += "T"
            case "C":
                dna2 += "G"
            case "G":
                dna2 += "C"
            case "T":
                dna2 += "A"
            case _:
                raise ValueError("Error: symbol in dna string is not a DNA nucleotide")
        


        # if symbol == "A":
        #     dna2 += "T"
        # elif symbol == "T":
        #     dna2 += "A"
        # elif symbol == "G":
        #     dna2 += "C"
        # elif symbol == "C":
        #     dna2 += "G"
        # else:
        #     raise ValueError("Error: symbol in string is not a DNA nucleotide.")
        
    return dna2


    

if __name__ == "__main__":
    main()