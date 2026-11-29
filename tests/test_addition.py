from src.matrix.matrix import Matrix
from src.fraction.fraction import Fraction
from src.matrix.addition import __add__

def test_addition() :
    A = Matrix([[1,2,3],[4,5,6],[7,8,9]])
    B = Matrix([[5,5,3],[4,0,1],[7,2,3]])
    C = Matrix([[6,7,6],[8,5,7],[14,10,12]])

    assert A + B == C

    D = Matrix([[Fraction(1,2),2],[Fraction(7,3),7]])
    E = Matrix([[Fraction(1,2),5],[2,Fraction(5,4)]])
    F = Matrix([[Fraction(1), Fraction(7)],[Fraction(13,3), Fraction(33,4)]])

    assert D + E == F
