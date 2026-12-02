# Instead of comparing every pair of strings, I give each string a canonical key that's identical for all anagrams of it. I build the key by counting letters into a 26-slot array, one slot per lowercase letter, and converting it to a tuple so it's hashable. I then use a hash map from key to list of strings, so each string is placed in its group with a single lookup. With n strings of length at most k, building a key is O(k) and the lookup is O(1) on average, so the whole thing is O(n · k), compared to O(n² · k) for checking every pair. It relies on the strings being lowercase English letters only, which is what makes 26 slots enough. For arbitrary characters I'd use a larger array or sort each string to build the key, at the cost of an extra log k factor.

class Solution:
    def letter_counts(self, s: str) -> list:
        counts = [0] * 26

        for a in s:
            counts[ord(a) - ord('a')] += 1

        return counts

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:        
        sorted_strs = {}

        for s in strs:
            key = tuple(self.letter_counts(s))
            if key in sorted_strs:
                sorted_strs[key].append(s)
            else:
                sorted_strs[key] = [s]

        return list(sorted_strs.values())