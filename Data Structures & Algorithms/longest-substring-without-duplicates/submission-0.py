class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        cap = set()
        left = 0
        n = len(s)
        best = 0
        
        for right in range(n):
            if s[right] not in cap:
                cap.add(s[right])
                best = max(best, right - left + 1)
            else:
                while s[right] in cap:
                    cap.remove(s[left])
                    left += 1
                cap.add(s[right])
        return best