def main():
    while True:
        from src import math # Imports the used module

        ######################
        # choosing operation #
        ######################

        print("""
        1: sum (+)\n
        2: subtraction (-)\n
        3: multiplication (*)\n
        4: division (/)\n
        5: power (**)\n
        6: square root (sqrt)\n""")

        # Grabs the choice from the user
        choice = str(input("What operation would you like to do (choose a number between 1 and 6)? > "))

        # Tests if the input is really an option
        if choice not in ["1", "2", "3", "4", "5", "6"]:
            print("You must choose something between 1 and 6!")
            continue

        # if/else statements for every operation

        # Sum
        if choice == "1":
            sum_a = float(input("Inform the A number for sum: " ))

            sum_b = float(input("Inform the B number for sum: "))

            print(math.sum(sum_a, sum_b))

        # Subtraction
        if choice == "2":
            subraction_a = float(input("Inform the A number for subtraction: "))

            subraction_b = float(input("Inform the B number for subtraction: " ))

            print(math.subtraction(subraction_a, subraction_b))

        # Multiplication
        if choice == "3":
            multiplication_a = float(input("Inform the A number for multiplication: "))

            multiplication_b = float(input("Inform the B number for multiplication: "))

            print(math.multiplication(multiplication_a, multiplication_b))

         # Division
        if choice == "4":

            division_a = float(input("Inform the A number for division: "))

            division_b = float(input("Inform the B number for division: "))

            print(math.division(division_a, division_b))

        # Power
        if choice == "5":
            
            power_a = float(input("Inform the A number for power: "))
        
            power_b = float(input("Inform the B number for power: "))
        
            print(math.power(power_a, power_b))

        # Square Root
        if choice == "6":

            sqrt_a = float(input("Inform the A number for square root: "))

            print(math.sqrt(sqrt_a))

        # Asks if the user wants to exit the application
        while True:
            wants_to_exit = str(input("""Do you want to exit the application?
(Y = Yes | N = No) > """)).upper()

            if wants_to_exit not in ["Y", "N"]:
                print("You must say Y (Yes) or N (No)!")
                continue
            else:
                break
        if wants_to_exit == "Y":
                break
        

if __name__ == '__main__':
    main()