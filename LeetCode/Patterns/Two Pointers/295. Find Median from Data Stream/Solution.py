class MedianFinder:

    def __init__(self):
        self.maxh, self.minh = [], []

    def addNum(self, num: int) -> None:
        if self.minh and num > self.minh[0] :
            heapq.heappush(self.minh, num)
        else :
            heapq.heappush(self.maxh, -1*num)
        
        if len(self.maxh) > len(self.minh) + 1 :
            val = -1* heapq.heappop(self.maxh)
            heapq.heappush(self.minh,val)

        if len(self.minh) > len(self.maxh) + 1 :
            val = heapq.heappop(self.minh)
            heapq.heappush(self.maxh,-1*val)

    def findMedian(self) -> float:
        if len(self.maxh) > len(self.minh) :
            return -1 * self.maxh[0]
        elif len(self.maxh) < len(self.minh) :
            return self.minh[0]
        return (-1*self.maxh[0] + self.minh[0]) / 2.0


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()