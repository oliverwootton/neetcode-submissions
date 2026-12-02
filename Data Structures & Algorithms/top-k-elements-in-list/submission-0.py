# O(n + m log m) -> m is the number of distinct numbers 
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for n in nums:
            freq[n] = freq.get(n, 0) + 1
        return sorted(freq, key=freq.get, reverse=True)[:k]