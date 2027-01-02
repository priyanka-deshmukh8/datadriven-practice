def count_under_limit(amounts, limit):
  cnt = 0
  total = 0
  amounts.sort()
  
  for num in amounts:
    if total + num < limit:
      total += num
      cnt += 1
    else:
      break
  return cnt
