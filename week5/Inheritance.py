class Person:
    def __init__(self,id,name):
        self.id=id
        self.name=name

class Student(Person):
    def __init__(self, id, name):
        super().__init__(id, name)

class Staff(Person):
    def __init__(self, id, name,tax_num):
        super().__init__(id,name)
        self.tax_num=tax_num

# define general staff
class General(Staff):
    def __init__(self, id,name,tax_num, rate_of_pay):
        super().__init__(id,name,tax_num)
        self.rate_of_pay=rate_of_pay

    def cal(self):
        c=int(self.rate_of_pay)-int(self.tax_num)
        print(f'The pay rate for the general staff member is {c}')
    
# define lecture staff

class Academic(Staff):
    def __init__(self, id,name,tax_num, publications):
        super().__init__(id,name,tax_num)
        self.publications=publications
    def view_name(self):
        return self.name
    def view_pub(self):
        return self.publications



g1=General(1,'lee',100,9900)
g1.cal()

dic=[]
a1=Academic(1,'lee',100,'aaaa')
a2=Academic(1,'lee',100,'bbbb')

dic.append({
    'name': a1.view_name(),
    'pub': a1.view_pub()
})

dic.append({
    'name': a2.view_name(),
    'pub': a2.view_pub()
})

result = {}

for item in dic:
    result.setdefault(item['name'], set()).add(item['pub'])

result = {name: len(pubs) for name, pubs in result.items()}
print(result)





