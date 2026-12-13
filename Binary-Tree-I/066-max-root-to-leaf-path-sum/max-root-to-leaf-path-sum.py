class Node:
  def __init__(self, val):
    self.val = val
    self.left = None
    self.right = None

def max_path_sum(root):
  if root is None:
    return float("-inf")

  if root.left == None and root.right == None:
    return root.val

  left_sum = max_path_sum(root.left)
  right_sum = max_path_sum(root.right)

  return root.val + max(left_sum, right_sum)


  
  