def main():
    """
    Special function that takes no inputs, produces no ouptuts, but that constitutes the runnable componenet of our program.
    """
    print("Substrings (and sublists)")

    # Python uses text[i: i+k] to indicate the substring of text that starts at position i and goes up to (but not including) i + k
    # Convenience: subtract top index - bottom index to give length (the string above has length k)

    s = "Hi Lovers"
    print(s[1:5])

    print(s[:7]) # same as s[0:7]
    print(s[4:]) # same as s[4:len(s)]

    # this applies to lists as well
    a = [0] *6
    for i in range(len(a)):
        a[i] = 2*i+1

    print(a)
    print(a[3:5])
    print(a[:3])
    print(a[4:])

    pattern = "ATA"
    text = "ATATAGCTATATCGATTATATA"
    print(pattern_count(pattern, text))

    print(text.count(pattern)) # this is very close to the function pattern_count() however it doesn't count the overlapping occurances.

    print(starting_indices(pattern,text))

def starting_indices(pattern: str, text: str) -> list[int]:
    """
    Finds the occurances where a pattern occurs in a longer text string.

    Parameters:
    - pattern (str)
    - text (str): the longer string

    Returns:
    int: The collection of starting positions where pattern occurs in text, with overlaps. e.g., "ATA" occurs at position 0 and 2 in "ATATA".
    """
    # this is all been written before.

    n = len(pattern)
    h = len(text)

    if n == 0 or h == 0:
        raise ValueError("Error: Pattern or text is an empty string.")
    
    if n > h:
        return 0
    
    positions = []
    
    # range over all starting positions, and if I find a match, append it to positions.
    for i in range(h-n+1):
        if text[i:i+n] == pattern:
            positions.append(i)


    return positions


def pattern_count(pattern: str, text: str) -> int:
    """
    Finds the number of times that a pattern occurs in a longer text string.

    Parameters:
    - pattern (str)
    - text (str): the longer string

    Returns:
    int: The number of times that patter occurs in text, with overlaps.
    """
    return len(starting_indices(pattern, text))
    
    # already been coded in another function: just call that function and use it. (sub)
    # # my code:
    # count = 0
    
    # for i in range(h-n+1):              # ranging through length of h will make smaller substrings once there are less than n# of symbols. Need to range from h-n+1 to get      all  substrings and no smaller substrings.
    #                                     # There are h-n+1 substrings of length n in a strings of length h (range from starting position 0 to h-n).
    #     if text[i:i+n] == pattern:
    #         count += 1
    
    # return count



if __name__ == "__main__":
    main()