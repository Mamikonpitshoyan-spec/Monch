# 1
# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         for i in range(len(nums)):
#             for j in range( i +1,len(nums)):
#                 if nums[i] + nums[j] == target:
#                     return [i,j]


# ---------------------------------------------------------------------------------------

# 9 palindrom
# class Solution:
#     def isPalindrome(self, x: int) -> bool:
#         x_str = str(x)
#         return x_str == x_str[::-1]
# ---------------------------------------------------------------------------------------


# 13 romanian number
# class Solution:
#     def romanToInt(self, s: str) -> int:
#         roman = {
#             'I': 1,
#             'V': 5,
#             'X': 10,
#             'L': 50,
#             'C': 100,
#             'D': 500,
#             'M': 1000
#         }

#         total = 0

#         for i in range(len(s)):
            
#             if i + 1 < len(s) and roman[s[i]] < roman[s[i+1]]:
#                 total -= roman[s[i]]
#             else:
#                 total += roman[s[i]]

#         return total

# ---------------------------------------------------------------------------------------


# 14    bayc chi ashxatum

# class Solution:
#     def longestCommonPrefix(self, strs: List[str]) -> str:
#         if not strs:
#             return ""
        
#         prefix = ""
        
        
#         min_len = min(len(s) for s in strs)
        
#         for i in range(min_len):
            
#             ch = strs[0][i]
            
            
#             for s in strs:
#                 if s[i] != ch:
#                     return prefix 
        
            
#             prefix += ch
        


# ---------------------------------------------------------------------------------------


# 20
# class Solution:
#     def isValid(self, s: str) -> bool:
#         dict_ = {'(':')', '{':'}', '[':']'}
#         stack = []

#         for char in s:
#             if char in dict_: 
#                 stack.append(dict_[char]) 
#             else:  
#                 if not stack or char != stack[-1]:
#                     return False
#                 stack.pop()  

#         return len(stack) == 0  

# ---------------------------------------------------------------------------------------

# 26
# class Solution:
#     def removeDuplicates(self, nums: List[int]) -> int:
#         if not nums:
#             return 0

   
#         i = 0
#         for j in range(1, len(nums)):
#             if nums[j] != nums[i]: 
#                 i += 1
#                 nums[i] = nums[j]  
#         return i + 1 

# ---------------------------------------------------------------------------------------
# 58     arandznacnuma texty u gtnuma erkarutyuny verji index i 
# class Solution:
#     def lengthOfLastWord(self, s: str) -> int:
#         lst = s.split()
#         return len(lst[-1])
# ---------------------------------------------------------------------------------------
# 125        jnjuma bolor nshannery u kpcnumnelov irar tesnuma palindrom a te voch
# class Solution:
#     def isPalindrome(self, s: str) -> bool:
#         cleaned = ''.join(c.lower() for c in s if c.isalnum())
#         return cleaned == cleaned[::-1]


# ---------------------------------------------------------------------------------------

# 136
# class Solution:
#     def singleNumber(self, nums: List[int]) -> int:
#         nums.sort()
#         i = 0
#         while i < len(nums) - 1:
#             if nums[i] != nums[i + 1]:
#                 return nums[i]
#             i += 2
#         return nums[-1]





# 2 dzevy internetic em nayel bayc chem haskacel
# class Solution:
#     def singleNumber(self, nums: list[int]) -> int:
#         result = 0
#         for num in nums:
#             result ^= num  
#         return result