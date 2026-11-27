class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product,zero_count = 1,0
        for val in nums:
            if val == 0:
                zero_count +=1
            else:
                product *= val
        #  IF there is more than 1 Zero IN that case all zero will return
        if zero_count > 1: return [0] * len(nums)
        

        output = [0] * len(nums)
        #  IF there is 1 zero in the zero value index a non zero value will be presnet
        if zero_count == 1:
            for inx,val in enumerate(nums):
                if val == 0: output[inx] = product
                else: output[inx] = 0

        # there is no zero to we can prceed by diving the value
        else:
            for inx,val in enumerate(nums):
                 output[inx] = product//val
        
        
        return output