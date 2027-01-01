# Brute-Force approach: Time complexity = O(n^2), Space complexity: O(1)

# def two_sum(nums, target):
#     for i in range(len(nums)):
#         for j in range(i + 1, len(nums)):
#             if nums[i] + nums[j] == target:
#                 return [i, j]

# print(two_sum([3, 2, 4], 6))

# Dictionary approach: Time complexity: O(n), Space complexity: O(n)
def two_sum(nums, target):
    seen = {}
    for i in range(len(nums)):
        complement = target - nums[i]
        if complement in seen:
            return [seen[complement], i]
        seen[nums[i]] = i

    return None

print(two_sum([3, 2, 4], 6))
print(two_sum([3, 3], 6))
print(two_sum([3, 4, 5], 10))