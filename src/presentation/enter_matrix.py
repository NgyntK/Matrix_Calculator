from src.matrix.matrix import Matrix
from src.fraction.fraction import Fraction

def enter_matrix():

    rows = int(input("Number of rows: "))
    columns = int(input("Number of columns: "))

    matrix = Matrix.zero(rows,columns)

    print("Give me the coefficients of the matrix.")
    print("Give me integers or fractions in the form: numerator/denominator")

    for i in range(rows):
        for j in range(columns):
            value = input(f"Value [{i}][{j}]: ")
            if "/" in value:
                numerator, denominator = value.split("/")
                matrix.data[i][j] = Fraction( int(numerator) , int(denominator) )
            else:
                matrix.data[i][j] = int(value)

    return matrix
