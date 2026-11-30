# class Node:
#   def __init__(self, val):
#     self.val = val
#     self.left = None
#     self.right = None

def breadth_first_values(root):

  if root == None:
    return []
  
  queue = [root]
  values = []
  
  while queue != []:
    current = queue.pop(0)
    values.append(current.val)

    if current.left != None:
      queue.append(current.left)

    if current.right != None:
      queue.append(current.right)

  return values

    

    