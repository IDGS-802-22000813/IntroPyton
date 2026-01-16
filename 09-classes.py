class OperasBas:
    num1=0
    num2=0
    res=0

    def __init__(self):
        self.num1=0
        self.num2=0


    def suma(self):
        self.res=self.num1 + self.num2
        print("El resultado de la suma es:", self.res)

    def main():
        obj=OperasBas()
        obj.suma()


if __name__ == "__main__":

    OperasBas.main()
        
