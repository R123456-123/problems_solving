class Solution:
    def countBits(self, n: int) -> List[int]:
        res = [] 

        for i in range(n + 1):
            cur = 0
            x = i
            while x:
                x &= x - 1
                cur += 1

            res.append(cur)

        return res 

        