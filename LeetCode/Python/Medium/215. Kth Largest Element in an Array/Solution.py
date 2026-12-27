class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        return self.QuickSelect(nums,k-1)

    
    def QuickSelect(self,nums : List[int], k: int) -> int :
        left,right = 0, len(nums)-1

        while True :
            if right <= left+1 :
                if right == left+1 and nums[right] > nums[left] :
                    nums[left],nums[right] = nums[right],nums[left]
                return nums[k]

            j = self.partition(nums,left,right)

            if j >= k :
                right = j-1
            if j <= k :
                left = j+1
            
    
    def partition(self,nums : List[int],l: [int], r: [int]) -> int :
        mid = (l+r) >> 1

        nums[mid], nums[l+1] = nums[l+1], nums[mid]

        if nums[l] < nums[r] :
            nums[l], nums[r] = nums[r], nums[l]
        if nums[l+1] < nums[r] :
            nums[l+1], nums[r] = nums[r], nums[l+1]
        if nums[l] < nums[l+1] :
            nums[l],nums[l+1] = nums[l+1], nums[l]

        pivot = nums[l+1]
        i = l+1
        j = r

        while True :
            while True :
                i +=1
                if not nums[i] > pivot :
                    break
            while True :
                j -= 1
                if not nums[j] < pivot :
                    break

            if i > j :
                break
            nums[i], nums[j] = nums[j], nums[i]

        nums[l+1], nums[j] = nums[j], nums[l+1]

        return j 