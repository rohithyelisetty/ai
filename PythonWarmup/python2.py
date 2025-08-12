def string_times(str, n):
  return str * n

def front_times(str, n):
  return str[:3] * n

def string_bits(str):
  return str[::2]

def string_splosion(str):
  return ''.join(str[: i + 1] for i in range(len(str)))

def last2(str):
  return sum(str[i : i + 2] == str[-2:] for i in range(len(str) - 2))

def array_count9(nums):
  return nums.count(9)

def array_front9(nums):
  return 9 in nums[:4]

def array123(nums):
  return sum(nums[i : i + 3] == [1, 2, 3] for i in range(len(nums))) > 0

def string_match(a, b):
  return sum(a[i : i + 2] == b[i : i + 2] for i in range(min(len(a), len(b)) - 1))

def double_char(str):
  return ''.join(c * 2 for c in str)

def lone_sum(a, b, c):
  return sum(i for i in [a, b, c] if [a, b, c].count(i) < 2)

def lucky_sum(a, b, c):
  return sum([a, b, c, -a-b-c][:[a, b, c, 13].index(13)])

def no_teen_sum(a, b, c):
  return sum(i for i in [a, b, c] if i not in [13, 14, 17, 18, 19])

def round_sum(a, b, c):
  return 10 * sum(k // 10 + (k % 10 >= 5) for k in [a, b, c])

def close_far(a, b, c):
  return ((abs(a - b) <= 1 and abs(a - c) >= 2) or (abs(a - c) <= 1 and abs(a - b) >= 2)) and abs(b - c) >= 2

def make_chocolate(small, big, goal):
  return max(goal % 5, goal - big * 5) if goal % 5 <= small and goal - big * 5 <= small else -1

def count_hi(str):
  return str.count("hi")

def cat_dog(str):
  return str.count("cat") == str.count("dog")

def make_bricks(small, big, goal):
  return goal % 5 <= small and goal - big * 5 <= small

def count_code(str):
  return sum(1 for i in range(len(str) - 3) if str[i : i + 2] == "co" and str[i + 3] == 'e')

def end_other(a, b):
  return a.lower().endswith(b.lower()) or b.lower().endswith(a.lower())

def xyz_there(str):
  return str.count("xyz") > str.count(".xyz")

def count_evens(nums):
  return sum(1 for num in nums if num % 2 == 0)

def big_diff(nums):
  return max(nums) - min(nums)

def centered_average(nums):
  return sum(sorted(nums)[1 : -1]) // (len(nums) - 2)

def sum13(nums):
  return sum(nums[i] for i in range(len(nums)) if not (nums[i] == 13 or (i != 0 and nums[i - 1] == 13)))

def sum67(nums):
  return (x := 1) * sum(((x := 0) if n == 6 else (n if x == 1 else ((x := 1) - 1 if n == 7 else 0))) for n in nums)

def has22(nums):
  return sum(nums[i : i + 2] == [2, 2] for i in range(len(nums))) > 0

# Rohith Yelisetty, 2025, pd 3