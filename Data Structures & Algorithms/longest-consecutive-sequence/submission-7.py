class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        current_length, longest = 1, 1
        sorted_arr = sorted(nums)

        for idx in range(1, len(sorted_arr)):
            if sorted_arr[idx] == sorted_arr[idx-1]:
                continue

            if sorted_arr[idx] - sorted_arr[idx-1] == 1:
                current_length += 1
            else:
                current_length = 1

            longest = max(longest, current_length)

        return longest