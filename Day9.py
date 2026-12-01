#_____________Tree Implementation_____________#
class Node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None

root= Node('A')
root.left=Node('B')
root.right=Node('c')

root.left.left=Node('D')
root.left.right=Node('E')
root.right.left=Node('F')
root.right.right=Node('G')

#____________________BST_____________#

def insert_recursive(root,val):
    if not root:
        return Node(val)
    if val<=root.data:
        root.left=insert_recursive(root.left,val)
    else:
        root.right=insert_recursive(root.right,val)
    return root


#_____________DFS_______________#

def dfs_iterative(root):
    if root is None:
        return
    stack = [root]
    while stack:
        current = stack.pop()
        print(current.data, end=" ")
        # Push right first so left is processed first
        if current.right:
            stack.append(current.right)
        if current.left:
            stack.append(current.left)

#__________BFS______________#
from collections import deque 
def bfs(root):
    if root is None:
        return
    queue=deque()
    queue.append(root)

    while queue:
        current=queue.popleft()
        print(current.data, end=" ")
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)

