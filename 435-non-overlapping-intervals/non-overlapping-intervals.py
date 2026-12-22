class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        sortend = [[n[1], n[0]] for n in intervals]
        sortedVals = sorted(sortend)
        removed = 0
        for i in range(len(sortedVals)):
            if i > len(sortedVals) - 2:
                    break
            while sortedVals[i][0] > sortedVals[i+1][1]:
                if (sortedVals[i][0] <= sortedVals[i+1][0]):
                    sortedVals.pop(i+1)
                else:
                    sortedVals.pop(i)
                removed += 1
                if i > len(sortedVals) - 2:
                    break            
        return removed