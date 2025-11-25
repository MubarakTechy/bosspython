class laptop:

    def __init__(self, brand, model, ram, storage, ):
     self.brand = brand 
     self.model = model 
     self.ram = ram
     self.storage = storage 

dwell = laptop("Dell", "XPS 15,", "16GB,", "512GB")
macbook = laptop("Apple", "MacBookPro,", "16GB,", "1TB")
hp = laptop("HP", "Spectre x360", "16GB", "1TB")
lenovol = laptop("lenovol", "ThinkPad X1", "16GB", "1TB")




print(dwell.brand, dwell.model, dwell.ram , dwell.storage)
print(macbook.brand, macbook.model, macbook.ram , macbook.storage)
print(hp.brand, hp.model, hp.ram , hp.storage)
print(lenovol.brand, lenovol.model, lenovol.ram , lenovol.storage)

