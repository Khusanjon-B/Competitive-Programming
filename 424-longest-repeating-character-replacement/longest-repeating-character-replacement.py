class Solution:
    
    def findMax(self, d):
        # maxkey = ""
        maxVal = 0
        for key, value in d.items():
            if value > maxVal:
                maxVal = value
                # maxkey = key
        return maxVal

    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        right = 0
        most = 0
        letters = {}
        while right < len(s):
            c = s[right]
            if c in letters.keys():
                letters[c] += 1
            else:
                letters[c] = 1

            # value = findMax(letters)
            while (right - left + 1 - self.findMax(letters)) > k:
                letters[s[left]] -= 1
                left += 1
            
            most = max(most, right - left + 1)

            right += 1
        return most