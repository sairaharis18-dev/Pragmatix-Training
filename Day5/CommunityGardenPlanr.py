#Reverse and swap Linked List
# Singly Linked List
#using Collctions and classes
class Node:# Blueprint of node
    def _init_(self,data):
        self.data=data #value
        self.next=None #Not pointing to the next address

def insert(head,data):
    newNode=Node(data) #Create an object
    if head is None: #No node in memory 
        head=newNode #Value of newNode copied to head
        return newNode
    temp=head
    while temp.next:
        temp=temp.next
    temp.next=newNode
    return head
# Only last node in linked list has next as NULL

def reverse(head):  ##Reverse Linked List Leetcode 206
    prev=None
    curr=head
    while curr:
        nextNode=curr.next 
        curr.next=prev
        prev=curr
        curr=nextNode  
    return prev

def swapNodes(head,a,b):
    if a==b:
        return head
    nodeA=None
    nodeB=None
    temp=head
    if temp.data==a:
        nodeA=temp
    if temp.data==b:
        nodeB=temp
    temp=temp.next
    if nodeA and nodeB:
        nodeA.data,nodeB.data=nodeB.data,nodeA.data
    return head


    
