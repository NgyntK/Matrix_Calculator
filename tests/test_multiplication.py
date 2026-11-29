from src.matrix.matrix import Matrix
from src.fraction.fraction import Fraction
from src.matrix.multiplication import __mul__


def test_multiplication() :
    A = Matrix([[2,Fraction(1,2),0],[Fraction(2,3),5,1]]) # 2 x 3
    B = Matrix([[Fraction(6,4),2],[1,6],[3,Fraction(1,2)]]) # 3 x 2
    C = Matrix([[Fraction(7,2), 7],[9, Fraction(191,6)]])
    D = Matrix([[Fraction(13,3),Fraction(43,4),2],[6,Fraction(61,2),6],[Fraction(19,3),4,Fraction(1,2)]])

    assert A * B == C
    assert B * A == D
