class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grouped = {}
        for i in strs:
            new_lst = []
            for j in i:
                new_lst.append(ord(j))

        

            sort_key = tuple(sorted(new_lst))


            if sort_key not in grouped:
                grouped[sort_key] = []

            grouped[sort_key].append(i)


        return list(grouped.values())