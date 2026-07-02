 #1
# n = int(input())
# print(n * (n + 1) // 2)

 # #2
# n = int(input())
# fact = 1
# for i in range(1, n + 1):
#     fact *= i
# print(fact)

# #3
# n = int(input())
# rev = 0
# while n > 0:
#     rev = rev * 10 + n % 10
#     n //= 10
# print(rev)

# #4
# n = int(input())
# count = 0
# while n > 0:
#     count += 1
#     n //= 10
# print(count)

# #5
# n = int(input())
# temp = n
# rev = 0
# while n > 0:
#     rev = rev * 10 + n % 10
#     n //= 10
# # print("Palindrome" if temp == rev else "Not Palindrome") 



#check for prime 
# n = int(input())

# for i in range(2, n):
#     if n % i == 0:
#         print("Not Prime")
#         break
# else:
#     print("Prime")                                        

# nums = [10, 20, 30, 40, 50]

# print(nums[0])    
# print(nums[-1])   

# nums[1] = 25
# print(nums)
       
# nums.append(60)
# nums.insert(2, 15)
# print(nums)  


# nums.extend([70, 80])
# print(nums)

# nums.remove(15)   
# nums.pop()        
# print(nums)

# print(len(nums))

# nums = [40, 10, 30, 20]
# nums.sort()
# print(nums)            

# new_nums = nums.copy()
# print(new_nums)

# print(sum(nums))   
# print(min(nums))  
# print(max(nums))

# cities = []

# for i in range(5):
#     city = input("Enter favorite city: ")
#     cities.append(city)

# cities.reverse()

# print("Cities in reverse order:", cities)

# A = {1, 2, 3, 4}
# B = {3, 4, 5, 6}

# print("Union:", A | B)
# print("Intersection:", A & B)
# print("Difference (A-B):", A - B)
# print("Difference (B-A):", B - A)
# print("Symmetric Difference:", A ^ B)

# t = (10, 20, 30, 40, 50)

# print("Tuple:", t)
# print("Length:", len(t))
# print("First element:", t[0])
# print("Last element:", t[-1])
# print("Slice:", t[1:4])
# print("Count of 20:", t.count(20))
# print("Index of 30:", t.index(30))

# t = (10, 20, 30, 40, 50)

# print("Tuple:", t)
# print("Length:", len(t))
# print("First element:", t[0])
# print("Last element:", t[-1])
# print("Slice:", t[1:4])
# print("Count of 20:", t.count(20))
# print("Index of 30:", t.index(30))

# class Stack:
#     def _init_(self):
#         self.stack+{}
#     def push(self, value)
#         self.stack.append(value)
#     def pop(self):
#         if else.is empty():
#             return "Stack underflow"
#         return seld.stack.pop()


# def twoSum(nums, target):
#     num_map = {}
#     for i, num in enumerate(nums):
#       complement = target - num
#         if complement in num_map:
#          return [num_map[complement], i]
#           num_map[num] = i


# def is_palindrome(num):
#     if num < 0:  
#         return False
    
#     original = num
#     reversed_num = 0
    
#     while num > 0:
#         digit = num % 10
#         reversed_num = reversed_num * 10 + digit
#         num //= 10
    
#     return original == reversed_num

# print(is_palindrome(1331)) 



# def longest_substring(s):
#     char_set = set()
#     left = 0
#     max_len = 0
#     max_sub = ""

#     for right in range(len(s)):
#         while s[right] in char_set:
#             char_set.remove(s[left])
#             left += 1
#         char_set.add(s[right])

#         if right - left + 1 > max_len:
#             max_len = right - left + 1
#             max_sub = s[left:right + 1]

#     return max_len, max_sub

# # Test
# s = "abcabcbb"
# length, substring = longest_substring(s)
# print(length) # 3
# print(substring) # "abc"

def isValid(s):
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}

    for char in s:
        if char in mapping: # closing bracket
            if not stack or stack.pop()!= mapping[char]:
                return False
        else: # opening bracket
            stack.append(char)

    return not stack 

print(isValid("()[]{}")) 
print(isValid("(]")) 
print(isValid("([)]")) 


class MyQueue:
    def __init__(self):
        self.in_stack = [] 
        self.out_stack = [] 

    def push(self, x):
        self.in_stack.append(x)

    def pop(self):
        self.peek() 
        return self.out_stack.pop()

    def peek(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
        return self.out_stack[-1]

    def empty(self):
        return not self.in_stack and not self.out_stack

# Usage
q = MyQueue()
q.push(1); q.push(2)
print(q.peek()) 
print(q.pop()) 
print(q.empty()) 


def dailyTemperatures(temperatures):
    n = len(temperatures)
    res = [0] * n
    stack = [] 

    for i, temp in enumerate(temperatures):
        
        while stack and temperatures[stack[-1]] < temp:
            prev_idx = stack.pop()
            res[prev_idx] = i - prev_idx
        stack.append(i)

    return res

print(dailyTemperatures([73,74,75,71,69,72,76,73]))


from collections import deque

def minDepth(root):
    if not root:
        return 0

    queue = deque([(root, 1)]) # node, depth

    while queue:
        node, depth = queue.popleft()
        # first leaf we hit = min depth
        if not node.left and not node.right:
            return depth
        if node.left:
            queue.append((node.left, depth + 1))
        if node.right:
            queue.append((node.right, depth + 1))

            def invertTree(root):
    if not root:
        return None

    # swap children
    root.left, root.right = root.right, root.left

    # recurse
    invertTree(root.left)
    invertTree(root.right)
    return root
    from collections import deque

def levelOrder(root):
    if not root:
        return []

    res = []
    queue = deque([root])

    while queue:
        level_size = len(queue)
        level = []

        for _ in range(level_size): # process one level
            node = queue.popleft()
            level.append(node.val)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        res.append(level)

    return res
