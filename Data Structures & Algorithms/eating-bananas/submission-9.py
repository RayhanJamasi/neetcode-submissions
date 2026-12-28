class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        piles = sorted(piles)
        k = -1
        left = 1
        right = piles[-1]
        min_k = max(piles)
        temp_k_works = False

        # 1 2 3 4 
        while left <= right:

            mid = (left + right) // 2

            temp_k_works = False
            temp_hours = 0
            temp_k = mid 
            for num in piles:
                temp_hours += math.ceil(num / temp_k)

            if temp_hours <= h:
                if temp_k < min_k: 
                    min_k = temp_k
                    temp_k_works = True

            if temp_k_works == True:
                right = mid - 1
            else:
                left = mid + 1

        if min_k == float("inf"):
            return -1
        
        return min_k