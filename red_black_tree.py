class Node:
    def __init__(self, key,color,left, right, parent):
        self.key = key
        self.color = color  # 'red' or 'black'
        self.left = left
        self.right = right
        self.parent = parent

class RedBlackTree:
    def __init__(self):
        self.nil = Node(None,'black',None, None  ,None)  # sentinel
        self.nil.left = self.nil
        self.nil.right = self.nil
        self.nil.parent = self.nil
        self.root = self.nil

def left_rotate(T, x):  
   y=x.right
   ####### handle the left node of y #######
   #change right child of x to be left of y
   #check if left child of y is not none so it will have parent to update else not update
   x.right=y.left
   if y.left != T.nil:  y.left.parent=x
   ####### handle the y node #######
   # check if x is the root then make y the root
   # check if x is left or right child of its parent so we can update right/left of parent of x to be y
   y.parent=x.parent
   if y.parent== T.nil:      T.root=y
   elif y.parent.right==x: y.parent.right=y
   else:                   y.parent.left=y
   y.left=x
   x.parent=y    
   
def right_rotate(T, x):  
   y=x.left
   ####### handle the right node of y #######
   #change right child of x to be left of y
   #check if right child of y is not none so it will have parent x else no
   x.left=y.right
   if y.right != T.nil:  y.right.parent=x
   ####### handle the y node #######
   # check if x is the root then make y the root
   # check if x is left or right child of its parent so we can update right/left of parent of x to be y
   y.parent=x.parent
   if y.parent== T.nil:      T.root=y
   elif y.parent.right==x: y.parent.right=y
   else:                   y.parent.left=y
   y.right=x
   x.parent=y    

def insert(T, key):
    new_child = Node(key,'red' ,T.nil, T.nil,T.nil)
    y = T.nil
    x = T.root
    #go until end of the tree to find the right place to insert the new node
    while x != T.nil:
        y = x
        if new_child.key < x.key: 
            x = x.left
        else:             
            x = x.right
    # 1- update parent of the new node
    # 2- check parent's left or right child depend on the new child's key 
    # 3- check if parent is none so the new nod is the root
    new_child.parent = y
    if  new_child.parent == T.nil:        
        T.root = new_child
    elif new_child.key <  new_child.parent.key:  
         new_child.parent.left = new_child
    else:                
         new_child.parent.right = new_child
    #chech and fix violations
    insert_fixup(T, new_child)

def color_uncle_case(new_child,uncle):
                new_child.parent.color = 'black'
                uncle.color = 'black'
                new_child.parent.parent.color = 'red'
                return new_child.parent.parent
                
def color_rotate_case(T,new_child,child_side,rotate1,rotate2):
                if new_child == getattr(new_child.parent, child_side): # it mean if new_child == new_child.parent.child_side
                    new_child = new_child.parent
                    rotate1(T, new_child) 
                new_child.parent.color = 'black'
                new_child.parent.parent.color = 'red'
                rotate2(T, new_child.parent.parent)
                return new_child

def insert_fixup(T, new_child):
    while new_child.parent.color == 'red':
        if new_child.parent == new_child.parent.parent.left:
            uncle = new_child.parent.parent.right
            if uncle.color == 'red':
              new_child=color_uncle_case(new_child,uncle)
            else:
              new_child=color_rotate_case(T,new_child,'right',left_rotate,right_rotate)
        else:
            uncle = new_child.parent.parent.left
            if uncle.color == 'red':
               new_child=color_uncle_case(new_child,uncle)
            else:
                new_child=color_rotate_case(T,new_child,'left',right_rotate,left_rotate)
    T.root.color = 'black'

# ---------- TEST TEST TEST ---------- #

def inorder(T, node):
    if node != T.nil:
        inorder(T, node.left)
        print(f"{node.key} ({node.color})", end="  ")
        inorder(T, node.right)

if __name__ == "__main__":
    T = RedBlackTree()
    for key in [41,38,31,12,19,8,40,39]:
        insert(T, key)
    print("Inorder traversal:")
    inorder(T, T.root)