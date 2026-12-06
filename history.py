class History:
    def __init__(self):
        self.history=[]
    def add_history1(self,num1,symbol,num2,ans):
        self.history.append(f"{num1} {symbol} {num2}={ans}")
    def add_history(self,symbol,num1,ans):
        self.history.append(f" {symbol} {num1} ={ans} ")
    def show(self):
        if not self.history:
            return f"there's nothing found in history "
        for his in self.history:
            print(his)
        return
    def clear_history(self):
        self.history.clear()


    