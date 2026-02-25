from operations.addition import Addition as Add
from operations.subtraction import Subtraction as Subtract
from operations.multiplication import Multiplication as Multiply
from operations.division import Division as Divide
from operations.square_root import SquareRoot as Sqrt

class CalculatorInterface:
    def __init__(self):
        self.user_input = []

    def get_input(self):
        raw_input = input("Insert two numbers.\n>")
        for number in raw_input.split():
            self.user_input.append(int(number))

    def calculate(self):
        addition = Add(self.user_input[0], self.user_input[1]).add()
        subtraction = Subtract(self.user_input[0], self.user_input[1]).subtract()
        multiplication = Multiply(self.user_input[0], self.user_input[1]).multiply()
        division = Divide(self.user_input[0], self.user_input[1]).divide()
        square_root1 = Sqrt(self.user_input[0]).square_root()
        square_root2 = Sqrt(self.user_input[1]).square_root()
        self.user_input = []

        print(f"Addition: {addition}\nSubtraction: {subtraction}\n"
            "Multiplication: {multiplication}\nDivision: {division}\n"
            "Square Root 1: {square_root1}\nSquare Root 2: {square_root2}")
