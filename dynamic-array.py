# array needs size, capacity and data to insert

class DnArray:
    def __init__(self):
        self.capacity = 3
        self.size = 0
        self.data = [None] * self.capacity


    def _resize(self):
        new_capacity = self.capacity * 2
        new_data = [None] * new_capacity
        
        for i in range(self.size):
            new_data[i] = self.data[i]
        
        self.data = new_data
        self.capacity = new_capacity    

    
    def append(self, value):
        if self.size == self.capacity:
            print("Array is full - getting new capacity")
            self._resize()            
        
        self.data[self.size] = value
        self.size += 1
        print("data is ", self.data, " - " , "size is ", self.size, "capacity is ", self.capacity)
        print(" ======================== ")
    
    
    def get(self, index):
        if index < 0 or index >= self.size:
            print("Invalid Index defined")
            return
        print(self.data[index])
        return self.data[index]
    
    
    def set(self, index, value):
        if(index < 0 or index >= self.size):
            print("Invalid Index - Not in bound")
            return
        self.data[index] = value
        print(self.data)     

         
            
        
            
     
            
        
print("=====1st class======")
dna = DnArray()
dna.append(3)
dna.append(8)
dna.get(2)        # Invalid Index
dna.append(4)
dna.append(10)
dna.get(0)         # 3
dna.append(13)     #  Array is full - no slot left
dna.get(3)         # 10


print("=====2nd class======")
dn1 = DnArray()   
dn1.append(100)
dn1.get(0)
dn1.append(10)


dn1.set(0,9)
dn1.set(2,10)

dn1.append(20)
dn1.append(30)
