class india():
    def capital(self):
        print("New dehli is the capital of india.")
    def laguage(self):
        print("hindu is the main laguage ,that is widely spoken in india.")
    def type(self):
        print("india is a developing country.")
class USA():
    def capital(self):
        print("washington dc  is the capital of the united state of amarica.")
    def laguage(self):
        print("english is the main laguage ,that is widely spoken in america.")
    def type(self):
        print("USA is one of the most developed country in the world.")
obj_ind = india()
obj_usa = USA()
for country in (obj_ind, obj_usa):
    country.capital()
    country.laguage()
    country.type()