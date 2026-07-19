class Node:
  def __init__(self, data, next=None):
    self.data = data
    self.next = next

class singlyLL:
  def __init__(self, head=None):
    self.head = head

  def insertAtEnd(self, value):
    temp = Node(value)

    if(self.head != None):
      t1 = self.head
      while(t1.next != None):
        t1 = t1.next
      t1.next = temp
    else:
      self.head = temp

  def insertAtStart(self, value):
    temp = Node(value)
    temp.next = self.head
    self.head = temp

  def insertAtMid(self, value, insertAfter):
    temp = Node(value)
    t1 = self.head

    if t1 == None :
      print("List is empty")
      return

    while(t1 != None):
      if(t1.data == insertAfter):
        temp.next = t1.next
        t1.next = temp
        return
      t1 = t1.next

  def deleteLL(self, value):

    if self.head == None :
      print("List is empty")
      return
    
    if (self.head.data == value):
      self.head = self.head.next
      return

    t1 = self.head
    prev = t1

    while(t1 != None):
      if( t1.data == value):
        prev.next = t1.next
        return
      else:
        prev = t1
        t1 = t1.next

  def printSinglyLL(self):
    temp = self.head
    
    if temp == None :
      print("List is empty")
      return
    
    while( temp != None ):
      print(temp.data)
      temp = temp.next


h1 = Node(10)
l1 = singlyLL(h1)
l1.insertAtEnd(20)
l1.insertAtEnd(30)
l1.insertAtEnd(40)
l1.insertAtEnd(50)
l1.insertAtStart(5)
l1.insertAtMid(795, 40)
l1.printSinglyLL()
print("---------------")
l1.deleteLL(795)
l1.deleteLL(5)
l1.printSinglyLL()