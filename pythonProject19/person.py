class Person:
    def __init__(self,name,age,address,contact_details):
        self.name=name
        self.address=address
        self.age=age
        self.contact_details=contact_details

    def show_details(self):
        print("name",self.name,"age",self.age,"address",self.address,"contact_details:",self.contact_details)
        

