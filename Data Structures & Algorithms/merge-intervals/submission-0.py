class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])

        res = [intervals[0]]
        for start, end in intervals[1:]:
            last = res[-1]
            if start <= last[1]:              # overlaps the last interval
                last[1] = max(last[1], end)   # extend it
            else:
                res.append([start, end])

        return res
            

        