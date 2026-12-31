def high_water_marks(readings):
    ans = [];
    maxi = float('-inf')
    for num in readings:
      maxi = max(maxi, num)
      ans.append(maxi)
    return ans
