class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for str in strs:
            count = [0] * 26

            for char in str:
                count[ord(char) - ord('a')] += 1

            key = tuple(count)

            if (key in groups):
                groups[key].append(str)
            else:
                groups[key] = [str]
                
        return list(groups.values())