#___________________Two sum problem solution using hash_______________

def two_sum(arr, target):
    seen = {}
    for i, num in enumerate(arr):
        required = target - num
        if required in seen:
            return [seen[required], i]
        seen[num] = i
    return []

print(two_sum([2, 7, 11, 15], 9))  # [0, 1]

#_________________Group ANagrams using default dict_____________________
from collections import defaultdict

def group_anagrams(words):
    groups = defaultdict(list)
    for word in words:
        key = ''.join(sorted(word))
        groups[key].append(word)
    return list(groups.values())

print(group_anagrams(['eat','tea','tan','ate','nat','bat']))


#__________________Longest consequtive sequesnce using sort and set

def longest_consecutive(arr):
    nums = set(arr)
    longest = 0

    for num in nums:

        # Start counting only if num is the beginning
        # of a consecutive sequence
        if num - 1 not in nums:

            current = num
            length = 1

            while current + 1 in nums:
                current += 1
                length += 1

            longest = max(longest, length)

    return longest


print(longest_consecutive([100, 4, 200, 1, 3, 2]))