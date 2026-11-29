from src.matrix.matrix import Matrix

"""
A method for adding two matrices.

Two matrices can be added if and only if they have the same dimensions.
In this case, each element of the first matrix is added to the corresponding element of the second matrix 
(the element in the same row and column).

**Please note:** Matrix addition is commutative.

"""

def __add__(A,B) :

    if not isinstance(A,Matrix) or not isinstance(B,Matrix) :
        raise TypeError("You need to provide matrices")
    if A.nb_lines != B.nb_lines or A.nb_columns != B.nb_columns :
        raise ValueError("The matrices must have the same dimensions.")

    result = Matrix.zero(A.nb_lines,A.nb_columns)

    for n in range(A.nb_lines) :
        for m in range(A.nb_columns) :
            result.data[n][m] = A.data[n][m] + B.data[n][m]

    return result
