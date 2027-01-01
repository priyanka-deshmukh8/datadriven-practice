def is_rotation(pattern, other):
     #DDNNOOODDNNOOO 
    if len(pattern) != len(other):
      return False 
    s = pattern + pattern
    if other in s:
      return True
    return False
