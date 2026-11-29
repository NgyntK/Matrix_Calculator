# ========================================================================
# Defining the Matrix class, which represents a mathematical matrix
# The coefficients of a matrix are fractions. 
# The `Fraction` class will then be responsible for all arithmetic operations, 
# while the `Matrix` class can focus exclusively on matrix operations.
# ========================================================================

from src.fraction.fraction import Fraction

class Matrix:

    # Constructor of the Matrix class
    # It allows the creation of a matrix from a list of lists

    def __init__(self, data):

        """
        Checking the structure of the matrix 
        Checking that : 
            the provided data is a list
            that each element of the main list is itself a list
            that all rows have the same length
            (This ensures that the matrix is rectangular)

        """

        if not isinstance(data, list):
            raise TypeError("Matrix data must be a list of lists")

        for row in data:
            if not isinstance(row, list):
                raise TypeError("Each row must be a list")

        if data and any(len(row) != len(data[0]) for row in data):
            raise ValueError("All rows must have the same length")

        """
        Checking that every coefficient is either an integer or a fraction
        Floats and other types of values are not accepted
        """
        for row in data:
            for value in row:
                if not isinstance(value, (int, Fraction)):
                    raise TypeError(
                        "Matrix coefficients must be integers or fractions"
                    )

        """
        Converting all coefficients to fractions

        Creating a new matrix in which all coefficients are represented as fractions
        If a coefficient is already a fraction, it is kept unchanged
        Otherwise, the integer is converted into a fraction
        """
        
        self.data = [
            [
                value if isinstance(value, Fraction) else Fraction(value)
                for value in row
            ]
            for row in data
        ]

    #Property returning the number of rows in the matrix
    @property
    def nb_lines(self):
        return len(self.data)

    # Property returning the number of columns in the matrix
    @property
    def nb_columns(self):
        if self.data == [] :
            return 0
        else :
            return len(self.data[0]) 

    def __eq__(self, other):
        if not (isinstance(self,Matrix) and isinstance(other,Matrix)) :
            return False
        if not (self.nb_lines == other.nb_lines and self.nb_columns == other.nb_columns):
            return False
        for i in range(self.nb_lines):
            for j in range(other.nb_columns):
                if self.data[i][j] != other.data[i][j] :
                    return False
        return True

    """
    A method that utilises addition, subtraction and multiplication. This helps to simplify the coding process.
    """
    def __add__(self, other):
        from .addition import __add__
        return __add__(self, other)

    def __sub__(self, other):
        from .subtraction import __sub__
        return __sub__(self,other)

    def __mul__(self, other):
        from .multiplication import __mul__
        return __mul__(self, other)

    def __rmul__(self, other):
        from .multiplication import __mul__
        return __mul__(other, self)
    
    """
    ====================================================================================================
    """

    # Property checking whether the matrix is a zero matrix
    @property
    def is_zero(self):
        if self.is_empty :
            return True
        for n in range(self.nb_lines) :
            for m in range(self.nb_columns) :
                if self.data[n][m] != Fraction(0) :
                    return False
        return True

    # Property checking whether the matrix is square
    @property
    def is_square(self): 
        return self.nb_lines == self.nb_columns

    # Property checking whether the matrix is empty
    @property
    def is_empty(self):
        if self.nb_lines == 0 or self.nb_columns == 0 :
            return True
        return False


    """
    Property checking whether the matrix is an identity matrix
    An identity matrix must first be square
    Its diagonal coefficients must be equal to 1
    All coefficients outside the main diagonal must be equal to 0
    """
    @property
    def is_identity(self):
        if not self.is_square :
            return False
        for n in range(self.nb_lines) :
            for m in range(self.nb_columns) :
                if n == m and self.data[n][m] != Fraction(1) :
                    return False
                elif n != m and self.data[n][m] != Fraction(0) :
                    return False
        return True

    """
    Class method used to create a zero matrix
    Useful for matrix calculations: 
        to generate matrices where the size is known but the coefficients are not
    """
    @classmethod
    def zero(cls, nb_lines , nb_columns ):
        if not isinstance(nb_lines, int) or not isinstance(nb_columns, int):
            raise TypeError("numbers of lines and colomns must be integers")

        if nb_lines < 0 or nb_columns < 0:
            raise ValueError("Dimensions cannot be negative")
        
        return cls([[ Fraction(0) for c in range(nb_columns)] for l in range(nb_lines)])

    """
        Class method used to create a identity matrix
        Useful for matrix calculations
    """
    @classmethod
    def identity(cls, nb_lines_columns):
            data = cls.zero(nb_lines_columns,nb_lines_columns).data
            for i in range(nb_lines_columns):
                 data[i][i] = Fraction(1)
            return cls(data)

    def __repr__(self):
        return str(self.data)


    

    