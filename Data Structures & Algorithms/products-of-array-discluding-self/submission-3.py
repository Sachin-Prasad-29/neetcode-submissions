class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        numLen = len(nums)
        prefixlist,sufixlist= [0] * numLen,[0] * numLen
        prefixlist[0],sufixlist[numLen-1] = 1,1

        for ind,val in enumerate(nums):
            if ind != numLen-1:
                prefixlist[ind +1] = prefixlist[ind] * val

        for ind,val in reversed(list(enumerate(nums))):
            if ind != 0:
                sufixlist[ind -1] = sufixlist[ind] * val


        response = []
        for i in range(numLen):
            response.append(prefixlist[i]*sufixlist[i])
        return response

