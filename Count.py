# count patterns 
#Input: [10, 60, 80, 30, 55]
#Output: 3
'''
Logic:
set the count at 0
go throught the given list of numbers
Check if number greater than 50, Increase the count by 1
Move the numbers to count, return count
'''
nums = [10, 60, 80, 30, 55]
def num_greater_value():
     count = 0
     for num in nums:
           if num > 50:
              count = num+1
           count = num
     return count
res = num_greater_value()
print(res)
