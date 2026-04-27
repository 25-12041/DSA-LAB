class Node:
    def __init__(self, data):
        self.data = data
        self.next = None 
        
def traverseLinkedList():
    current = head
    while (current):
        print(current.data, end=" -> ")
        current = current.next
        
node1 = Node('About You by 1975')
head = node1

def insertNodeAtTheBeginning(data):
    global head
    newNode = Node(data)
    
    if(head == None):
        head == newNode
    else:
        newNode.next = head
        head = newNode
        
def insertNodeAtTheEnd(data):
    global head
    newNode = Node(data)
    
    if(head == None):
        head == newNode
    else:
        current = head
        while(current.next != None):
            current = current.next
        current.next = newNode
        
def insertNodeAfterGivenNote(data, node):
    global head 
    newNode = Node(data)
    
    if(head == None):
        head = newNode
    else:
        current = head.next
        prev = head
        while(prev.data != node):
            prev = current
            current = current.next
    
    if(current == None):
        print('The note does not exist')
        return
    
    newNode.next = current
    prev.next = newNode
        
node1 = Node('About You by 1975')
head = node1

insertNodeAtTheEnd('Risk It All by Bruno Mars')
insertNodeAtTheEnd('Song ng isusugal ang lahat para sa isang tao')
insertNodeAtTheBeginning('Yellow by Coldplay')
insertNodeAtTheBeginning('Song ng may inaadmire')
insertNodeAfterGivenNote('Araw-Araw by Ben&Ben', 'Yellow by Coldplay')
insertNodeAfterGivenNote('Song ng pinipili araw araw', 'Araw-Araw by Ben&Ben')

traverseLinkedList()