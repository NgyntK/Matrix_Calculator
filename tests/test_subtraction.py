from src.matrix.matrix import Matrix
from src.fraction.fraction import Fraction
from src.matrix.subtraction import __sub__

def test_subtraction() :
    A = Matrix([[1,2,3],[4,5,6],[7,8,9]])
    B = Matrix([[5,5,3],[4,0,1],[7,2,3]])
    C = Matrix([[-4,-3,0],[0,5,5],[0,6,6]])

    assert A - B == C

    D = Matrix([[Fraction(1,2),2],[Fraction(7,3),7]])
    E = Matrix([[Fraction(1,2),5],[2,Fraction(5,4)]])
    F = Matrix([[0,-3],[Fraction(1,3),Fraction(23,4)]])

    assert D - E == F

