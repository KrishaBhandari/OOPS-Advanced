class Father:
    def skill1(self):
        print("Anger")

class Mother:
    def skill2(self):
        print("Creativity")

class Child(Father, Mother):
    pass

c = Child()

c.skill1()
c.skill2()