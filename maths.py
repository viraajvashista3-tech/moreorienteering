class p_e:
    def sum(self,nums,target):
        d = {}
        for i, num in enumerate(nums):
            if target - num in d:
                return (d[target - num],i)
            d[num] = i
x = int(input("Put the sum you want searched for: "))
print("Index 1 = %d, Index 2 = %d"%p_e().sum((10,20,30,40,50,60,70),x))