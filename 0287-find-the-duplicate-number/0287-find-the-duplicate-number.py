class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        #detects cycle, moving pattern keep note!
        slow=nums[0]
        fast=nums[0]
        while True:
            slow=nums[slow]
            fast=nums[nums[fast]]
            if slow==fast:
                break
        # slow2 from beginning, slow from intersection point->meet at cycle start
        slow2=nums[0]
        while slow!=slow2:
            slow=nums[slow]
            slow2=nums[slow2]
        return slow


        