class Club:
    def __init__(self,name="",secretary=""):
        self.name=name
        self.secretary=secretary
        self.members=[]
    def add_members(self,member_name):
        self.members.append(member_name)
    def organize_event(self):
        print("The club is organizing an event")

class GDG(Club):
    def __init__(self, name, secretary,tech_stack):
        super().__init__(name, secretary)
        self.tech_stack=tech_stack
    def organize_event(self):
        print("GDG")

obj=GDG("Aditya","Shivu","love")
obj.organize_event()

print(obj.name)

a=Club()
a.organize_event()
print(a.name,obj.name)