# The inner loop (while) only starts at the beginning of a sequence. Sequences don't overlap, so each unique value is walked at most once. That's O(n) for building the set, O(n) for the outer loop and O(n) for all the inner loops combined, so O(n) overall on average."

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)

        longest = 0

        for num in num_set:
            if num-1 not in num_set:
                length = 1
                while num + length in num_set:
                    length += 1
                longest = max(longest, length)
        return longest