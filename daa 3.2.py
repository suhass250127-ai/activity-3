def topKFrequent(nums, k):
    freq = {}
    
    
    for num in nums:
        freq[num] = freq.get(num, 0) + 1
    
   
    bucket = [[] for _ in range(len(nums) + 1)]
    
    for num, count in freq.items():
        bucket[count].append(num)
    
    result = []
    
    for i in range(len(bucket)-1, -1, -1):
        for num in bucket[i]:
            result.append(num)
            if len(result) == k:
                return result

print(topKFrequent([1,1,1,2,2,3], 2))