from input_handler import InputHandler
from calculator import Calculator
from history import History
from scientific_calculation import Scientific
class Calculatorapp:
    def __init__(self):
        self.ans=None
        self.record=History()
        self.handle=InputHandler()
        self.sci=Scientific()
        self.normal=Calculator()
        self.operator=["sqrt","cos","sine","tan"]
        self.signs=["+","-","*","/","%","**"]
    def first_number(self):
        while True:
            if self.ans is None:
              num1=self.handle.get_number("enter the first number:")
              return num1
            else:
                choice=input(f"use the previous answer? {self.ans} (yes/no):").lower().strip()
                if choice=="yes":
                   num1=self.ans
                   return num1
                else:
                    num1=self.handle.get_number("enter the first number")
                    return num1
    def user_intake(self):
        while True:
            user=self.handle.take_order("continue ? (yes/no)")
            if user=="yes":
               print("it's ok")
               return
            elif user=="no":
               self.record.show()
               return f"stop"
            else:
               print("invalid command")
    def scieces(self):
        while True:
            num1=self.first_number()
            for op in self.operator:  
                print(op)
            symbol=self.handle.symbol("enter the operand :")
            self.sci.set_number(num1)
            try:
                self.ans=self.sci.sciens(symbol) 
            except ZeroDivisionError:
                print("can't be divisible by zero")
                continue
            except ValueError:
                print("can't not be squared")
                continue
            print(self.ans)
            self.record.add_history(num1,symbol,self.ans)
            end=self.user_intake()
            if end=="stop":
                print("calcultion end ")
                return
    def normal_calculator(self):
        print("/ welcome to normal calculator ")
        while True:
            num1=self.first_number()
            for sin in self.signs:
               print(sin)
            symbol=self.handle.sign("enter the operator :")
            num2=self.handle.get_number("enter the second number:")
            self.normal.set_numbers(num1,num2)
            try:
               self.ans=self.normal.calculator(symbol)
               self.record.add_history1(num1,symbol,num2,self.ans)
            except ZeroDivisionError:
               print("can't be divisible by zero")
               continue
            print(f"answer:{self.ans}" )
            end=self.user_intake()
            if end=="stop":
               print("calculation end ")
               return
    def main(self):  
        while True:
            print("===WELCOME TO SCIENTIFIC AND CALCULATIOR===")
            print("1. normal calculation")
            print("2, scientific calculation ")
            print("3. exit")
            command=input("select an option:")
            if command =="1":
                self.normal_calculator()
            elif command=="2":
                self.scieces()
            elif command=="3":
                print("goodbye hope you enjoy the calcular!!")
                break
            else:
                print("wrong input")
if __name__=="__main__":
    app=Calculatorapp()
    app.main()

