#===============================================
# The coefficients of a matrix are fractions. 
# The `Fraction` class will then be responsible for all arithmetic operations, 
# while the `Matrix` class can focus exclusively on matrix operations.
#===============================================

class Fraction :

    def __init__(self, numerator, denominator = None ):

        """
        Initialize a fraction with a numerator and a denominator.
        The numerator and denominator must be integers.
        If no denominator is provided, it defaults to 1.
        A denominator equal to zero is not allowed.
        """

        if not (isinstance(numerator, int) and (denominator is None or isinstance(denominator, int))):
            raise TypeError("Numerator and denominator must be integers")
        
        self.numerator = numerator

        if denominator is None :
            denominator = 1

        if denominator == 0 :
            raise ZeroDivisionError("denominator can't be zero")
        
        self.denominator = denominator

    def simplify(self) : # (a/b)

        """
        Return the fraction in its simplest form.

        The greatest common divisor (GCD) of the numerator
        and denominator is used to reduce the fraction.

        The denominator is always kept positive.
        If the fraction is already simplified, return itself.
        """

        a,b = self.numerator , self.denominator

        if a == 0 :
            return Fraction(0)

        if b < 0 : # By convention, the “-” is placed in the numerator
            a,b = -a , -b

        divisor = self.gcd()

        return Fraction(a//divisor , b//divisor )


    def gcd(self): 

        """
        Calculate the greatest common divisor (GCD)
        of the numerator and denominator for simplify the fraction.

        gcd(a,b) = gcd(b,a) = gcd(a,b-a) = gcd(-a,b) = gcd(a,-b) = gcd(-a,-b)
        """

        a, b = abs(self.numerator), abs(self.denominator)

        if a == 0:
            return b
        if b == 0 or a == b:
            return a
        if a > b:
            a, b = b, a

        return Fraction(a, b-a).gcd()


    def __eq__(self, other):

        """
            **Method for comparing fractions:** The same number can be represented by several equivalent fractions. 
            To compare two fractions, we can rewrite them with a common denominator and then compare their numerators.
        """

        if isinstance(other, int):
            other = Fraction(other)

        if not isinstance(other, Fraction):
            return False

        return (
            self.numerator * other.denominator
            == other.numerator * self.denominator
        )

    """
        A method that utilises addition, subtraction and multiplication. This helps to simplify the coding process.
    """

    def __add__(self,other) : 

        if isinstance(other, int):
            other = Fraction(other)

        if not isinstance(other, Fraction):
            raise TypeError("variables must be fractions")
        
        a,b = self.numerator , self.denominator
        c,d = other.numerator , other.denominator
        
        return Fraction( a*d + c*b , b*d ).simplify()

    def __radd__(self, other):
        return self.__add__(other)


    def __sub__(self,other) : 
    
        if isinstance(other, int):
            other = Fraction(other)
    
        if not isinstance(other, Fraction):
            raise TypeError("variables must be fractions")
        
        a,b = self.numerator , self.denominator
        c,d = other.numerator , other.denominator
            
        return Fraction( a*d - c*b , b*d ).simplify()

    def __rsub__(self, other):
        if isinstance(other, int):
            other = Fraction(other)

        return other.__sub__(self)


    def __mul__(self,other) : 
        
        if isinstance(other, int):
            other = Fraction(other)
        
        if not isinstance(other, Fraction):
            raise TypeError("variables must be fractions")
        
        a,b = self.numerator , self.denominator
        c,d = other.numerator , other.denominator
                
        return Fraction( a*c , b*d ).simplify()

    def __rmul__(self, other):
        return self.__mul__(other)

    """
        =============================================================================================
    """


    def __repr__(self):
        
        """
        Return the fraction as a string.

        If the denominator is equal to 1, the fraction is
        represented as an integer. Otherwise, it is represented
        in the form numerator/denominator.
        """

        if self.denominator == 1 :
            return str(self.numerator)
        return f"{self.numerator}/{self.denominator}"
