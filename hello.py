import json 

v = {"vipul":29 ,"vishal":25}
print(type(v))
b = json.dumps(v)
print(b)
print(type(b))
    
print("Welcom to OOPS world...")


class CAR:


    def __init__(self,CAR_TYPE, CAR_NAME, CAR_COLOR, CAR_MANUFATURER):
        self.CAR_TYPE = CAR_TYPE
        self.CAR_NAME = CAR_NAME
        self.CAR_COLOR = CAR_COLOR
        self.CAR_MANUFATURER = CAR_MANUFATURER


    def function_1(self):
        print(f"Car Type : {self.CAR_TYPE}\n"\
              f"car name: {self.CAR_NAME}\n"\
              f"car color : {self.CAR_COLOR}\n"\
              f"car manufature: {self.CAR_MANUFATURER}")
        
        return ""


    
    def function_2(self):
        pass



obj_1 =  CAR("SUV", "FORD" ,"NAVY BLUE","NORTH USA")

print(obj_1.function_1())

