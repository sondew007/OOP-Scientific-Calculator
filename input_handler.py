class InputHandler:
    def get_number(self,num1):
        while True:
            try:
              return float(input(num1))
            except ValueError:
                print("wrong information inserted .pls re'enter again")
    def sign(self,sin):
        while True:
                signs=["+","-","*","/","%","**"]
                op=input(sin).strip()
                if op not in signs:
                    print("wrong data inserted")
                else:
                     return op
    def take_order(self,command):
        commands=["yes","no"]
        while True:
            commandi=input(command).strip().lower()
            if commandi in commands:
               return commandi
            else:
               print("wrong command ")
    def symbol(self,side):
        while True:
            operator=["sqrt","cos","sine","tan"]
            command=input(side).lower().strip()
            if command in operator:
                return command
            else:
                 print("invalid command")
                 
             


