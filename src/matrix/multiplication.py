from src.matrix.matrix import Matrix
from src.fraction.fraction import Fraction

"""
Two matrices can be multiplied if and only if the number of columns in the first matrix is equal 
to the number of rows in the second matrix.

In this case, each element of the resulting matrix is obtained by multiplying the elements of 
a row of the first matrix by the corresponding elements of a column of the second matrix, then adding the products.

**The size of the resulting matrix** is determined by the number of rows in the first matrix 
and the number of columns in the second matrix.

**Please note:** Matrix multiplication is not commutative, meaning that, in general, A × B ≠ B × A.
"""

def __mul__(A,B) :

    if not isinstance(A,(Matrix,int)) or not isinstance(B,(Matrix,int)) :
        raise TypeError("You need to provide matrices")

    if isinstance(A,int) and isinstance(B,Matrix) :
        result = Matrix.zero(B.nb_lines,B.nb_columns)
        for i in range(B.nb_lines):
            for j in range(B.nb_columns):
                result.data[i][j] = A*B.data[i][j]
        return result 

    if isinstance(B,int) and isinstance(A,Matrix) :
            result = Matrix.zero(A.nb_lines,A.nb_columns)
            for i in range(A.nb_lines):
                for j in range(A.nb_columns):
                    result.data[i][j]= B*A.data[i][j]
            return result 
    
    if A.nb_columns != B.nb_lines :
        raise ValueError("Matrices cannot be multiplied")

    result = Matrix.zero(A.nb_lines,B.nb_columns)
    
    for i in range(A.nb_lines) :
        for j in range(B.nb_columns) :

            sum = Fraction(0)

            for u in range(A.nb_columns) :
                sum += A.data[i][u]*B.data[u][j]

            result.data[i][j] = sum

    return result