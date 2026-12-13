class Node:
  def __init__(self, val):
    self.val = val
    self.left = None
    self.right = None

def tree_min_value(root):

  numbers = []
  
  def nums(root):
    if root is None:
      return

    numbers.append(root.val)
    nums(root.left)
    nums(root.right)

  nums(root)

  min = numbers[0]
  for element in numbers:
    if element < min:
      min = element

  return min

