class BinaryNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
    
        
   
        
root = BinaryNode(5)

        
root.left = BinaryNode(6)
root.right = BinaryNode(7)  


root.left.left = BinaryNode(16)
root.left.right = BinaryNode(17)    


root.right.left  = BinaryNode(26)
root.right.right  = BinaryNode(27)      
