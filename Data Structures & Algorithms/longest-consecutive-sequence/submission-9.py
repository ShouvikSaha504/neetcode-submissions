class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        sort_nums = sorted(set(nums))
        new_lst = [sort_nums[0]]
        lst = []

        for i in range(1, len(sort_nums)):
            if sort_nums[i-1] +1 == sort_nums[i]:
                new_lst.append(sort_nums[i])

            else:
                if len(new_lst) > len(lst):
                    lst = new_lst

                new_lst = [sort_nums[i]]

        if len(new_lst) > len(lst):
            lst = new_lst
        return len(lst)
                    