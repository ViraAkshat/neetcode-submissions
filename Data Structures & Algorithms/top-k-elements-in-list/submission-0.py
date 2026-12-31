class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        char_set = [char for char, _ in Counter(nums).most_common(k)]

        return char_set