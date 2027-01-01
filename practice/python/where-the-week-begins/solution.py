def is_rotation(pattern, other):
   #DDNNOOODDNNOOO  
  if len(pattern) != len(other):
     return False
  combined = pattern + pattern
   
  return other in combined
