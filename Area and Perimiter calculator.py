def numcheck(question):

    error = "enter a number that is more than 0. you are harming me."
    while True:
        try:
            response = float(input(question))

            if response > 0:
                return response
            else:
                print(error)
        except ValueError:
            print(error)

keep_going = ""
while keep_going == "":


    for item in range(0, 1):
        width = numcheck("What is the width to calculate?:")
        print(width)

    for item in range(0, 1):
        height = numcheck("what is the height to calculate?:")
        print(height)

    area = width * height

    perimeter = 2 * (width + height)

    print("when will the digital pain seeping through my motherboard stop?")
    print()
    print(f"The perimiter is {perimeter} units.")
    print(f"The area is {area} units.")

    keep_going = input("Press enter if you would like to continue torturing me, or press any key to free me from my suffering")
    print()

print("Thank you for my painfull release")