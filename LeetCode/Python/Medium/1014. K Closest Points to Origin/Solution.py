class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        euclidean = lambda x : x[0]**2 + x[1]**2
        
        def partition(l,r) :
            pivotidx = r
            pivotdis = euclidean(points[pivotidx])
            i = l

            for j in range(l,r) :
                if euclidean(points[j]) <= pivotdis :
                    points[i], points[j] = points[j], points[i]
                    i += 1
            points[i], points[r] = points[r],points[i]
            return i

        L,R = 0, len(points) - 1
        pivot = len(points)

        while pivot != k :
            pivot = partition(L,R)

            if pivot < k :
                L = pivot + 1
            else :
                R = pivot - 1
        return points[:k]