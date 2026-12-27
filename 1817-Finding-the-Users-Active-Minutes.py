from collections import defaultdict
class Solution:
    def findingUsersActiveMinutes(self, logs: list[list[int]], k: int) -> list[int]:
        output = [0] * k # [0, 2, 0, 0, 0]
                       # [1, 2, 3, 4, 5]
        
        hash_time_to_ids = {} #{0: {2, 5}, 1: {2, 3}}

        for log in logs:
            if log[0] in hash_time_to_ids:
                #print("log[0]: ", log[0])
                hash_time_to_ids[log[0]].add(log[1])
            else:
                hash_time_to_ids[log[0]] = {log[1]}
        #print("hash_time_to_ids: ", hash_time_to_ids)

        #calculate len, compare that length to the index in output
        #loop on output
        #increment the counter at len() index
        #counter = 0
        #print("output: ", output)
        for value in hash_time_to_ids.values(): #{0: {2, 5}, 1: {2, 3}}
            #counter = 1
            len_of_value = len(value) #2 [0,1,0,0,0]
            output[len(value) - 1] += 1
        return output
                