
# basic tree structure
class TreeNode:
    def __init__(self,value):
        self.value = value
        self.children = []
     
    def addChild(self, child_node):
        self.children.append(child_node)
        
    
    def print_tree(self):
        print(self.value)

        for child in self.children:
            child.print_tree()    
        
             

root = TreeNode(10)

node20 = TreeNode(20) 
node30 = TreeNode(30) 
node40 = TreeNode(40) 

node50 = TreeNode(50)        
node60 = TreeNode(60) 

print("================")
print(root.value)
print(root.children)




root.addChild(node20)
root.addChild(node30)
root.addChild(node40)

print("================")
root.print_tree()

# print(root.value)
# print(root.children)

print("================")
# for child in root.children:
#     print(child.value)
    
    

node20.addChild(node50)    
node20.addChild(node60)       
node20.print_tree() 


print("================")
root.print_tree()

