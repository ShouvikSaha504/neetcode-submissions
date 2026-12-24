class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = {}

        for i in nums:
            freq_dict[i] = freq_dict.get(i, 0) + 1

        res = dict(sorted(freq_dict.items(), key = lambda item : item[1], reverse = True)[:k])

        return list(res.keys())
        