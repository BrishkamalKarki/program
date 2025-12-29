
class Today():
    sal: int=  'adffgx'
    job: str="dangerous person"

    def todayt(self,salary:int,work:str) -> None:
        print(f" His job is {self.job} and salary is {self.sal}")
        print(salary,work)

brishkamal: Today=Today()
brishkamal.todayt(999999999999999999,"dangerous_person")
print( type(brishkamal))


class Maths:
    topic: str = "Multiplication"
    num: int = 999

    def number(self):
        print(self.topic,self.num)

value=Maths()
value.number()

# here, no object is required

class Maths:
    topic: str = "Multiplication"
    num: int = 999

    @staticmethod
    def number():
        print(" Didn't i say this doesnot requires object any object property.")

value=Maths()
value.number()