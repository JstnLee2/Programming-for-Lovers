def main():
    print("variables")

    # Comment your code Frequently!


    j = 14      #int
    x = -2.3 #float
    yo_world = "Hi"  #str, this is snake_case
    statement = True  #bool

    print(j, x, yo_world, statement)

    # Python uses dynamic typing (type of variable can change)

    yo_world = 2.718
    statement = "I hate Python :)"

    print(type(j), type(x), type(yo_world), type(statement))

    print(2*(j+5))
    print(x/4 + 3.16)

    # Python even allows mixed type math

    print(x*j)

    # we have three additional operations
    print(14/3) # 4.66667...
    print(14//3)  # this is integer division (4)
    print(14%3)  # this gives us the remainder (2)
    print(14**3) # this ives us 14 to the power of 3 (2744)



if __name__ == "__main__":
    main()

