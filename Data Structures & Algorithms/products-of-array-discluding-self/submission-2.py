class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prd = 1
        zero_count = 0
        non_zero_flag = 0

        for n in nums:
            if n!=0:
                prd = n*prd
                non_zero_flag = 1
            else:
                zero_count += 1
        
        res = []
        for n in nums:
            if non_zero_flag == 0 or zero_count > 1:
                res = [0]*len(nums)
                break
            elif n!=0 and zero_count == 0:
                res.append(int(prd/n))
            elif n!=0 and zero_count == 1:
                res.append(0)
            else:
                res.append((int(prd)))

        
        return res