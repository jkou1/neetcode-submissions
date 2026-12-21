from typing import List
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # let's iterate over the elts, but use our pointer as the rightmost, "third" elt
        # we will perform a 2 pointer decrementing/incrementing with the other 2 pointers

        # outer ptr start at ind 2
        nums = sorted(nums)
        res_list = []

        for i in range(len(nums)-2):
            if i != 0 and (nums[i] == nums[i-1]):
                continue
            if nums[i] > 0:
                break
            # now here we do the setting of the 2 lesser ptrs
            lp, rp = i+1, len(nums)-1

            while lp < rp:
                cur_sum = nums[lp] + nums[rp] + nums[i]

                if cur_sum == 0:
                    res_list.append([nums[i], nums[lp], nums[rp]])
                    lp += 1
                    rp -= 1
                    while lp < rp and nums[lp] == nums[lp-1]:
                        lp += 1
                    while lp < rp and nums[rp] == nums[rp+1]:
                        rp -= 1
                elif cur_sum < 0:
                    lp += 1
                else:
                    rp -= 1
        
        return res_list