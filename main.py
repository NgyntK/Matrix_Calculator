# ==========================================
# Matrix_Calculator
# A Python project for matrix calculations
# ==========================================

from src.matrix.matrix import Matrix
from src.presentation.enter_matrix import enter_matrix

def main():
    print("================================")
    print("Welcome to Matrix_Calculator")
    print("================================")

    work = True

    while work :

        print("\nWhat would you like to do?")
        print("1: Add two matrices")
        print("2: Subtract two matrices")
        print("3: Multiply a matrix by an integer or two matrix")
        print("0: Exit")
    
        print("\nGive me a number :")
        choice = int(input("\nYour choice : "))

        if choice == 1 :
            print("\n--- Addition of two matrices ---")
            # Saisir les deux matrices
            print("Give me the first matrix : ")
            print("For Matrix 1 : ")
            A = enter_matrix()
            print("Give me the second : ")
            print("For Matrix 2 : ")
            B = enter_matrix()
            resultat = A + B 
            print(resultat)

        elif choice == 2 :
            print("\n--- Subtraction of two matrices ---")
            print("Give me the first matrix : ")
            print("For Matrix 1 : ")
            A = enter_matrix()
            print("Give me the second : ")
            print("For Matrix 2 : ")
            B = enter_matrix()
            resultat = A - B 
            print(resultat)

        elif choice == 3 :
            print("\n--- Multiplication of matrix by an integer or two matrices ---")
            


        elif choice == 0 :
            print("Goodbye!")
            work = False

        else:
            print("Invalid choice!")


   


if __name__ == "__main__":
    main()

