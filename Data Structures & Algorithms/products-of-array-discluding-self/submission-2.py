class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        # lst_val = []
        # for i in range(len(nums)):
            
        #         res_fin = 1
        #         for j in range(len(nums)):
        #             if i != j:
        #                 res_fin *= nums[j]



        #         lst_val.append(res_fin)

        # return lst_val


        lst_num = [1] * len(nums)

        pref = 1

        for i in range(len(nums)):
            lst_num[i] = pref
            pref *= nums[i]
        suf = 1
        for i in range(len(nums)-1, -1, -1):
            lst_num[i] *= suf
            suf *= nums[i]

        return lst_num

        