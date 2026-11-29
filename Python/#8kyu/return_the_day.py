def whatday(num):
  arr = ["Wrong, please enter a number between 1 and 7", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
  if (num > 0 and num <=7): return arr[num]
  else: return arr[0]
print(whatday(20))