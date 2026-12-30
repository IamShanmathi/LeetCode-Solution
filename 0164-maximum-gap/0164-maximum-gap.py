class Solution:
    def maximumGap(self, nums: list[int]) -> int:
        n = len(nums)
        if n < 2:
            return 0
        lo, hi = min(nums), max(nums)
        if lo == hi:
            return 0

        bucket_size = max(1, (hi - lo) // (n - 1))
        bucket_count = (hi - lo) // bucket_size + 1
        buckets = [[float("inf"), float("-inf")] for _ in range(bucket_count)]

        for x in nums:
            idx = (x - lo) // bucket_size
            if x < buckets[idx][0]:
                buckets[idx][0] = x
            if x > buckets[idx][1]:
                buckets[idx][1] = x

        ans = 0
        prev_max = lo
        for b_min, b_max in buckets:
            if b_min > b_max:
                continue
            ans = max(ans, b_min - prev_max)
            prev_max = b_max
        return ans
        