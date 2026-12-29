class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)
        res = r

        def canShip(cap):
            ships, currcap = 1, cap
            for w in weights:
                if currcap - w < 0:
                    ships += 1
                    if ships > days:
                        return False
                    currcap = cap
                currcap -= w
            return True

        while l <= r:
            mid = l + ((r - l) // 2)

            if canShip(mid):
                res = min(res, mid)
                r = mid - 1
            else:
                l = mid + 1

        return res
            