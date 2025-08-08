#Lab 2 (part2)
#student name: Ryan Jung
#student number: 79324828

from tkinter import *
#do not import any more modules

#do not change the skeleton of the program. Only add code where it is requested.
class Rational:
    """ this class implements the complex number type 
        it stores the complex number from
        two data fields: 
            real and imaginary
        Operation:
            add, subtract, multiply and divide for complex numbers
            toString
        Class name was kept as original to avoid conflicts
    """
    def __init__(self, real: int = 0, imaginary: int = 0) -> None:
        """initializer stores the complex number""" 
        self.real = real
        self.imaginary = imaginary
    
    def add(self, secondComplex):
        """adds 'this' rational to secondRational
           returns the result as a rational number (type Rational)
        """
        if secondComplex.real == "NaN" or secondComplex.imaginary == "NaN":
            return Rational("NaN","NaN")
        else:
            return Rational(self.real + secondComplex.real, self.imaginary + secondComplex.imaginary)
    
    def subtract(self, secondComplex):
        """subtracts secondComplex from 'this' complex to 
           returns the result as a complex number (type Rational)
        """
        if secondComplex.real == "NaN" or secondComplex.imaginary == "NaN":
            return Rational("NaN","NaN")
        else:
            return Rational(self.real - secondComplex.real, self.imaginary - secondComplex.imaginary)

    def multiply(self, secondComplex):
        """multiplies 'this' rational to secondComplex
           returns the result as a complex number (type Rational)
        """
        if secondComplex.real == "NaN" or secondComplex.imaginary == "NaN":
            return Rational("NaN","NaN")
        else:
            return Rational(self.real * secondComplex.real - self.imaginary * secondComplex.imaginary, self.real * secondComplex.imaginary + self.imaginary * secondComplex.real)

    def divide(self, secondComplex):
        """divides 'this' rational by secondComplex
           returns the result as a complex number (type Rational)
        """
        if self.real == "NaN" or self.imaginary == "NaN":
            return Rational("NaN","NaN")
        elif secondComplex.real == 0 and secondComplex.imaginary == 0:
            return Rational("NaN","NaN")  # Division by 0 returns NaN
        else:
            denominator = secondComplex.real ** 2 + secondComplex.imaginary ** 2
            realPart = (self.real * secondComplex.real + self.imaginary * secondComplex.imaginary) / denominator
            imaginaryPart = (self.imaginary * secondComplex.real - self.real * secondComplex.imaginary) / denominator
            return Rational(realPart, imaginaryPart)

    def toString(self):
        """ returns a string representation of 'this' complex number
            the format is: real + imaginary i (if the real or the imaginary part is 0, it is not shown)
            if the real part or imaginary part is NaN (not given), it returns "NaN"
            if denominator is 0, it just returns "NaN" (not a number)
        """
        # if the real or imaginary part is NaN (data field empty), return NaN
        if self.real == "NaN" or self.imaginary == "NaN":
            return "NaN"
        # if the imaginary part is 0, return the real part only
        if self.imaginary == 0:
            return str(self.real)
        # if the real part is 0, return the imaginary part only
        elif self.real == 0:
            return str(self.imaginary) + "i"
        # determine sign of the imaginary part
        elif self.imaginary == 1:
            return str(self.real) + " + i"
        elif self.imaginary < 0:
            return str(self.real) + " - " + str(abs(self.imaginary)) + "i"
        else:
            return str(self.real) + " + " + str(self.imaginary) + "i"

class GUI:
    """ this class implements the GUI for our program
        use as is.
        The add, subtract, multiply and divide methods invoke the corresponding
        methods from the Rational class to calculate the result to display.
    """
    def __init__(self):
        """ The initializer creates the main window, label and entry widgets,
            and starts the GUI mainloop.
        """
        window = Tk()
        window.title("RN") #Rational Numbers
       
        # Labels and entries for the first rational number
        frame1 = Frame(window)
        frame1.grid(row = 1, column = 1, pady = 10)
        Label(frame1, text = "Complex 1:").pack(side = LEFT)
        self.complex1Real = StringVar()
        Entry(frame1, width = 5, textvariable = self.complex1Real, 
              justify = RIGHT, font=('Calibri 13')).pack(side = LEFT)
        Label(frame1, text = "+").pack(side = LEFT)
        self.complex1Imaginary = StringVar()
        Entry(frame1, width = 5, textvariable = self.complex1Imaginary, 
              justify = RIGHT, font=('Calibri 13')).pack(side = LEFT)
        Label(frame1, text = "i").pack(side = RIGHT)
        
        # Labels and entries for the second rational number
        frame2 = Frame(window)
        frame2.grid(row = 3, column = 1, pady = 10)
        Label(frame2, text = "Complex 2:").pack(side = LEFT)
        self.complex2Real = StringVar()
        Entry(frame2, width = 5, textvariable = self.complex2Real, 
              justify = RIGHT, font=('Calibri 13')).pack(side = LEFT)
        Label(frame2, text = "+").pack(side = LEFT)
        self.complex2Imaginary = StringVar()
        Entry(frame2, width = 5, textvariable = self.complex2Imaginary, 
              justify = RIGHT, font=('Calibri 13')).pack(side = LEFT)
        Label(frame2, text = "i").pack(side = RIGHT)
        
        # Labels and entries for the result rational number
        # an entry widget is used as the output here
        frame3 = Frame(window)
        frame3.grid(row = 4, column = 1, pady = 10)
        Label(frame3, text = "Result:     ").pack(side = LEFT)
        self.result = StringVar()
        Entry(frame3, width = 10, textvariable = self.result, 
              justify = RIGHT, font=('Calibri 13')).pack(side = LEFT)

        # Buttons for add, subtract, multiply and divide
        frame4 = Frame(window) # Create and add a frame to window
        frame4.grid(row = 5, column = 1, pady = 5, sticky = E)
        Button(frame4, text = "Add", command = self.add).pack(
            side = LEFT)
        Button(frame4, text = "Subtract", 
               command = self.subtract).pack(side = LEFT)
        Button(frame4, text = "Multiply", 
               command = self.multiply).pack(side = LEFT)
        Button(frame4, text = "Divide", 
               command = self.divide).pack(side = LEFT)
               
        mainloop()
        
    def add(self): 
        (rational1, rational2) = self.getBothRational()
        result = rational1.add(rational2)
        self.result.set(result.toString())
    
    def subtract(self):
        (rational1, rational2) = self.getBothRational()
        result = rational1.subtract(rational2)
        self.result.set(result.toString())
    
    def multiply(self):
        (rational1, rational2) = self.getBothRational()
        result = rational1.multiply(rational2)
        self.result.set(result.toString())
    
    def divide(self):
        (rational1, rational2) = self.getBothRational()
        result = rational1.divide(rational2)
        self.result.set(result.toString())

    def getBothRational(self):
        """ Helper method used by add, subtract, multiply and divide methods"""
        try:
            real1 = eval(self.complex1Real.get())
            imaginary1 = eval(self.complex1Imaginary.get())
            complex1 = Rational(real1, imaginary1)

            real2 = eval(self.complex2Real.get())
            imaginary2 = eval(self.complex2Imaginary.get())
            complex2 = Rational(real2, imaginary2)
            return (complex1, complex2)
        except:
            return(Rational("NaN","NaN"), Rational("NaN","NaN")) #if an entry value is missing, cause NaN

if __name__ == "__main__": GUI()