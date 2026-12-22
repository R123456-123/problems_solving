class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)       # [0,0,0,0]

        p = 1
        for i in range(len(nums)):  # [1,] p = 1
            res[i] = p              # [1,1,] p = 2
            p = nums[i] * p         # [1,1,2,] p = 8 
                                    # [1,1,2,8]

        s = 1
        for j in range(len(nums) - 1,-1,-1):
            res[j] = res[j] * s
            s = nums[j] * s           

            #[1,1,2,8] s = 6
            #[1,1,12,8] s = 24
            #[1,24,12,8] s = 48
            #[48,24,12,8]

        return res