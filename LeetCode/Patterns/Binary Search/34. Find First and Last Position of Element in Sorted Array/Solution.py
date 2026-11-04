class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def findbound(is_first : bool) -> int :
            l,r = 0, len(nums)-1
            bound = -1

            while l <= r :
                mid = (l+r)//2
                if nums[mid] == target :
                    bound = mid
                    if is_first :
                        r = mid-1 
                    else :
                        l = mid+1
                elif nums[mid] < target :
                    l = mid+1
                else :
                    r = mid-1

            return bound

        first = findbound(True)
        
        if first == -1 :
            return [-1,-1]
        
        last = findbound(False)

        return [first,last]