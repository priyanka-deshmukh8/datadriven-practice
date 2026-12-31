from collections import Counter
def summarize_numbers(nums):
  #mean
  if len(nums) == 0 :
    return {
    "mean" : None,
    "median" : None,
    "modes" : []
  }
  mean = sum(nums)/len(nums);
  
  #Median
  arr = sorted(nums);
  n = len(arr)
  
  if n % 2 == 1:
    median = arr[n//2]
  else:
    median = (arr[n//2 -1 ] + arr[n//2])/2;
    
  #MOde
  freq = Counter(nums);
  max_freq = max(freq.values())
  
  modes = sorted([
    num for num, count in freq.items()
    if(count == max_freq)
  ])
  return {
    "mean" : mean,
    "median" : median,
    "modes" : modes
  }
