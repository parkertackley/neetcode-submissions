class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for n in nums:
            count[n] = 1 + count.get(n, 0)

        freq = [[] for _ in range(len(nums) + 1)]
        for n, f in count.items():
            freq[f].append(n)

        res = []
        for n in range(len(freq) - 1, -1, -1):
            for num in freq[n]:
                res.append(num)
                if len(res) == k:
                    return res

        return res