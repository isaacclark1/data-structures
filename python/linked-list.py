class Node:
  def __init__(self, value):
    self.value = value
    self.next = None
    
class LinkedList:
  def __init__(self):
    self.head = None
    
  def append(self, value):
    new_node = Node(value)
     
    if not self.head:
      self.head = new_node
      return
    
    current = self.head
    
    while current.next:
      current = current.next
    
    current.next = new_node
  
  def prepend(self, value):
    new_node = Node(value)
    new_node.next = self.head
    self.head = new_node
    
  def delete(self, value):
    current = self.head
    prev = None
    
    while current:
      if current.value == value:
        if prev:
          prev.next = current.next
        else:
          self.head = current.next
          
        return True # Value found and deleted
      
      prev = current
      current = current.next
      
    return False
  
  def find(self, value):
    current = self.head
    
    while current:
      if current.value == value:
        return True
      
      current = current.next
      
    return False
  
  def __iter__(self):
    current = self.head
    
    while current:
      yield current.value
      current = current.next
      
  def __repr__(self):
    return "LinkedList([" + " -> ".join(repr(value) for value in self) + "])"
  
ll = LinkedList()
ll.append(1)
ll.append(2)
ll.append(3)
ll.append(4)
ll.append(5)
ll.delete(3)
print(ll.find(2))

ll.prepend(0)

print(ll)