class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        counter = defaultdict(int)

        for i in nums:
            counter[i] += 1
        
        frequency = [[] for i in range(0, 1001)]


        for item, count in counter.items():
            frequency[count].append(item) 
            

        answers = []

        for i in range(1000, 0, -1):
            answers.extend(frequency[i])

            if len(answers) == k:
                break

        return answers
        


        
