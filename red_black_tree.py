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
        elif new_child.key > x.key:
            x = x.right
        else:
            return (f"{key} already available in tree.\n") #to handle duplicates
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

def get_black_height(T):
    count=0
    root_duplicate=T.root
    while(root_duplicate!=T.nil):
        if (root_duplicate.color=="black"):
            count+=1
        root_duplicate=root_duplicate.left
    return count

def get_height(T):
    return get_height_nodes(T, T.root)

def get_height_nodes(T, node):
    if node == T.nil:
        return 0
    return 1 + max(get_height_nodes(T, node.left), get_height_nodes(T, node.right))

def get_size(T):
        return get_size_nodes(T,T.root)

def get_size_nodes(T,node):
        if (node == T.nil):
            return 0
        return 1 + get_size_nodes(T, node.left) + get_size_nodes(T, node.right)


def search(T, key):
    current = T.root
    while current != T.nil:
        if key < current.key:
            current = current.left
        elif key > current.key:
            current = current.right
        else:
            return current
    return T.nil



# ---------- TEST TEST TEST ---------- #

def inorder(T, node):
    if node != T.nil:
        inorder(T, node.left)
        print(f"{node.key} ({node.color})", end="  ")
        inorder(T, node.right)


def load_dictionary(T, filename):
    try:
        with open(filename, 'r') as file:
            count = 0
            for line in file:
                word = line.strip()
                if word:
                    insert(T, word)
                    count += 1
            print(f"Loaded {count} words from {filename}")
    except FileNotFoundError:
        print(f"Error: {filename} not found")


# ---------- TEST WITH DICTIONARY.TXT ---------- #
if __name__ == "__main__":

    T_int = RedBlackTree()
    int_keys = [41, 38, 31, 12, 19, 8, 40, 39]

    print(f"Inserting: {int_keys}")
    for key in int_keys:
        insert(T_int, key)

    print("Inorder traversal (should be sorted):")
    inorder(T_int, T_int.root)

    print("\n\ninteger tree test:")
    print(f"Size: {get_size(T_int)}")
    print(f"Height: {get_height(T_int)}")
    print(f"Black height: {get_black_height(T_int)}")

    print("\n--- Integer Search Tests ---")
    test_ints = [19, 41, 100, 8, 31]
    for key in test_ints:
        result = search(T_int, key)
        if result != T_int.nil:
            print(f"  {key} - FOUND")
        else:
            print(f"  {key} - NOT FOUND")


    T_str = RedBlackTree()
    load_dictionary(T_str, "Dictionary.txt")

    print("\nInorder traversal for string testing (first 30 words):")
    # Simple way to print first 30 without nonlocal
    result_list = []


    def collect_words(T, node, limit):
        if node != T.nil and len(result_list) < limit:
            collect_words(T, node.left, limit)
            if len(result_list) < limit:
                result_list.append(f"{node.key} ({node.color})")
            collect_words(T, node.right, limit)


    collect_words(T_str, T_str.root, 30)
    print("  ".join(result_list))

    print("\n--- String Tree Info ---")
    print(f"Size: {get_size(T_str)}")
    print(f"Height: {get_height(T_str)}")
    print(f"Black height: {get_black_height(T_str)}")

    print("\n--- String Search Tests ---")
    test_strings = ["apple", "banana", "zebra", "python", "mazen", "compu", "geo", "xyz"]
    for word in test_strings:
        result = search(T_str, word)
        if result != T_str.nil:
            print(f"  '{word}' - FOUND")
        else:
            print(f"  '{word}' - NOT FOUND")

    # Test 1: Insert new word "nc" as a new unique word
    print("\n--- Test 1: Insert new word 'nc' ---")
    print(f"Search for 'nc' before insertion: {'FOUND' if search(T_str, 'nc') != T_str.nil else 'NOT FOUND'}")

    before_size = get_size(T_str)
    before_height = get_height(T_str)

    insert(T_str, "nc")

    after_size = get_size(T_str)
    after_height = get_height(T_str)

    print(f"Size before: {before_size}, after: {after_size} (increase: {after_size - before_size})")
    print(f"Height before: {before_height}, after: {after_height}")
    print(f"Search for 'nc' after insertion: {'FOUND' if search(T_str, 'nc') != T_str.nil else 'NOT FOUND'}")

    # Test 2: Try to insert duplicate "apple" (should be ignored)
    print("\n--- Test 2: Insert duplicate 'apple' ---")
    print(f"Search for 'apple' before insertion: {'FOUND' if search(T_str, 'apple') != T_str.nil else 'NOT FOUND'}")

    before_size = get_size(T_str)
    before_height = get_height(T_str)

    insert(T_str, "apple")  # apple already exists in dictionary

    after_size = get_size(T_str)
    after_height = get_height(T_str)

    print(f"Size before: {before_size}, after: {after_size} (should be same - no change)")
    print(f"Height before: {before_height}, after: {after_height} (should be same)")
    print(f"Duplicate 'apple' was {'IGNORED' if before_size == after_size else 'INSERTED (BUG!)'}\n\n")

    T_manual_string_insertion = RedBlackTree()
    words = ["dog", "cat", "bird", "fish", "ant", "zebra", "lion", "tiger"]

    print(f"Inserting: {words}")
    for word in words:
        insert(T_manual_string_insertion, word)

    print("Inorder traversal (should be alphabetical):")
    inorder(T_manual_string_insertion, T_manual_string_insertion.root)

    print("\n\n--- Manual Tree Info ---")
    print(f"Size: {get_size(T_manual_string_insertion)} (expected: {len(words)})")
    print(f"Height: {get_height(T_manual_string_insertion)}")
    print(f"Black height: {get_black_height(T_manual_string_insertion)}")
    print("\n\n")

    T_dup = RedBlackTree()
    dup_keys = [5, 3, 7, 3, 5, 7, 3]
    print(f"Inserting with duplicates: {dup_keys}")
    for key in dup_keys:
        insert(T_dup, key)

    print(f"Final size (duplicates should be ignored): {get_size(T_dup)}")
    print("Inorder traversal (unique values only):")
    inorder(T_dup, T_dup.root)
    print("\n\n")

    T_empty = RedBlackTree()
    print(f"Empty tree size: {get_size(T_empty)}")
    print(f"Empty tree height: {get_height(T_empty)}")
    print(f"Empty tree black height: {get_black_height(T_empty)}")
    print(f"Search in empty tree: {search(T_empty, 'anything') != T_empty.nil}")


    T_single = RedBlackTree()
    insert(T_single, 42)
    print("Inserted single node: 42")
    print(f"Size: {get_size(T_single)}")
    print(f"Height: {get_height(T_single)}")
    print(f"Black height: {get_black_height(T_single)}")
    print(f"Root color: {T_single.root.color} (should be black)")
