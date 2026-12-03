class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join([str(len(string)) + ":" + string for string in strs])


    def decode(self, s: str) -> List[str]:
        count = ""
        result = []
        index = 0

        while index < len(s):
            c = s[index]
            if c != ':':
                count += c
                index += 1
                continue
            start = index + 1
            index = int(count) + start
            result.append(s[start:index])
            count = ""

        return result
