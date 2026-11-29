from src.matrix.matrix import Matrix

"""
Two matrices can be subtracted if and only if they have the same dimensions.

In this case, each element of the first matrix is subtracted by the corresponding element of the second matrix 
(the element in the same row and column).

**Please note:** Matrix subtraction is not commutative, meaning that A - B ≠ B - A.
"""

def __sub__(A,B) :

    if not isinstance(A,Matrix) or not isinstance(B,Matrix) :
        raise TypeError("You need to provide matrices")
    if A.nb_lines != B.nb_lines or A.nb_columns != B.nb_columns :
        raise ValueError("The matrices must have the same dimensions.")

    result = Matrix.zero(A.nb_lines,A.nb_columns)

    for n in range(A.nb_lines) :
        for m in range(A.nb_columns) :
            result.data[n][m] = A.data[n][m] - B.data[n][m]

    return result
