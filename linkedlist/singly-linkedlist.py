class Node:
    def __init__(self, value):
        self.value = value
        self.next = None        

        
class LinkedList:
    def __init__(self):
        self.head = None
            
    # add element in beggining
    def add_first(self,value):
        new_node = Node(value)

        # new_node points to current head
        new_node.next = self.head
        
        # update the head to new_node
        self.head = new_node
    
    def add_last(self,value):
        new_node = Node(value)
        
        # if there is no node inlinkedlist - attach head to this node
        if self.head == None:
           self.head = new_node
           return
       
        # start from head 
        current = self.head
        
        while current.next is not None:
            current =  current.next
            
        current.next = new_node
               
    
    def print_list(self):
        current = self.head
        
        while current is not None:
            print(current.value, end="-->")
            current = current.next
        print("None")        
                

ll = LinkedList()
ll.add_first(40)
ll.add_first(30)
ll.add_first(20)

print("====================") 
ll.print_list() # 20-->30-->40-->None


## Adding new data in last
ll.add_last(100) 
ll.add_last(200) 
 
print("====================") 
ll.print_list() 
