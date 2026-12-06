class Calculator:
    def __init__(self):
        self.num1=None
        self.num2=None
    def set_numbers(self,num1,num2):
        self.num1=num1
        self.num2=num2
    def addition(self):
        return self.num1 + self.num2
    def subtraction(self):
        return self.num1 - self.num2
    def multiplicaton(self):
        return self.num1 * self.num2
    def division(self):
        return self.num1 / self.num2
    def modulus(self):
        return self.num1 % self.num2
    def exponential(self):
        return self.num1 ** self.num2
    def calculator(self,sign):
        menu={
            "+":self.addition,
            "-":self.subtraction,
            "*":self.multiplicaton,
            "/":self.division,
            "%":self.modulus,
            "**":self.exponential
        }
        return menu[sign]()

    
         

