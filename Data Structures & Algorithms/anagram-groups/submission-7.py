class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        counts = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord('a')] += 1
            key = ""
            for n in count:
                key += str(n) + ","
            counts[key].append(s)

        res = []
        for value in counts.values():
            res.append(value)

        return res