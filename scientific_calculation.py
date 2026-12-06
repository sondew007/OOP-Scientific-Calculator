import math
class Scientific:
    def __init__(self):
        self.num1=None
    def set_number(self,num1):
        self.num1=num1
    def square_root(self):
        return math.sqrt(self.num1)
    def consine(self):
        return math.cos(math.radians(self.num1))
    def sine(self):
        return math.sin(math.radians(self.num1))
    def tang(self):
        return math.tan(math.radians(self.num1))
    def sciens(self,sign):
        science={
                 "sqrt":self.square_root,
                 "cos":self.consine,
                 "sine":self.sine,
                 "tan":self.tang
        }
        return science[sign]()
    


