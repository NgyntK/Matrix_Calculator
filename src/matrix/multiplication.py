from src.matrix.matrix import Matrix
from src.fraction.fraction import Fraction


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