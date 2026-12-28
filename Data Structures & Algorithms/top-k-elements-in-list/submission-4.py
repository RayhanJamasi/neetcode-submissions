class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = {}
        buckets = [[] for _ in range(len(nums) + 1)]
        sort = []
        result = []

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        for key in freq:
            frequency = freq[key]
            buckets[frequency].append(key)

        buckets = buckets[::-1]
        
        for bucket in buckets:
            for num in bucket:
                result.append(num)
                k -= 1

                if k == 0:
                    return result

        return result
        

    