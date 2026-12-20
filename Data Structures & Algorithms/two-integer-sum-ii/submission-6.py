class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        res_list = []

        lp = 0
        rp = len(numbers)-1

        while lp < rp:
            cur_sum = numbers[lp] + numbers[rp]

            if cur_sum == target:
                return [lp+1, rp+1]
            elif cur_sum < target:
                lp += 1
            else:
                rp -= 1
            
            