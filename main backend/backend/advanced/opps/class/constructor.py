
# class person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#         print(self.name,self.age)
#
#
#
# obj=person("amal",44)
# # object creation
# obj1=person("anju",66)


# class company:
#     def __init__(self,name,salary):
#         self.name=name
#         self.salary=salary
#     def disip(self):
#         print(self.name,self.salary)
#
# obj=company("amal",440000)
# obj.disip()
#
# obj1=company("anju","6600000")
# obj.disip()



class Students:
    clg_name = 'st.Xaviers clg vaikom'
    def __init__(self,name,roll_no,place):
        self.name = name
        self.roll_no = roll_no
        self.place = place

    def get_data(self):
        print(f'name:-{self.name}\n,roll_no:-{self.roll_no}\n,place:-{self.place}\n,clg_name:-{Students.clg_name}')
        
    
    def get_mark(self,maths,phy,che,cs):
        self.maths = maths
        self.phy = phy
        self.che = che
        self.cs = cs
        
    
    def print_mark(self):
        print(f'maths:-{self.maths}\n,physics:-{self.phy}\n,chemistry:-{self.che}\n,cs:-{self.cs}')
        
        
    def get_Avarage(self):
        avarage = (self.maths+self.phy+self.che+self.cs)/4
        print(f'mark in percentage:- {avarage}%')
        
        if avarage <= 50:
            print("failed")
        else:
            print('passed')
        
        
print("\n\n\n\n\n\n------------------- answers--------------------------------\n\n")

std1=Students('abin',1,'piravom')
std1.get_data()
std1.get_mark(20,30,40,50)
std1.print_mark()
std1.get_Avarage()


print("\n\n---------------------------------------------------")

std2=Students('leena',10,'klm')
std2.get_data()
std2.get_mark(80,90,70,90)
std2.print_mark()
std2.get_Avarage()
