class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = 0
        for s in arr:
            if arr.count(s) == 1:
                count += 1
                if count == k:
                    return s
        return ""