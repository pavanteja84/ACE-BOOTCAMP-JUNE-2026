class Student:
    def __init__(self,name,branch,id):
        self.sname=name
        self.sbranch=branch
        self.sid=id
    @classmethod
    def clm(cls):
        return "I am class method"
    @staticmethod
    def res(fname,lname):
        return f"{fname} {lname}"
    def name(self):
        print(self.name)
    def __repr__(self):
        return f"{self.sname},{self.sbranch},{self.sid}"
    def __str__(self):
        return f"{self.sname},{self.sbranch},{self.sid}"
s1=Student("xyz","abc",123)
s2=Student("xyz","abc",123)
print(s1)
print(s2)
print(s1.clm())
s3 =Student.res("My","Friend")
print(s3)