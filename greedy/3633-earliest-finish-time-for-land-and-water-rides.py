# You are given two categories of theme park attractions: land rides and water rides.

# Land rides
# landStartTime[i] – the earliest time the ith land ride can be boarded.
# landDuration[i] – how long the ith land ride lasts.
# Water rides
# waterStartTime[j] – the earliest time the jth water ride can be boarded.
# waterDuration[j] – how long the jth water ride lasts.
# A tourist must experience exactly one ride from each category, in either order.

# A ride may be started at its opening time or any later moment.
# If a ride is started at time t, it finishes at time t + duration.
# Immediately after finishing one ride the tourist may board the other (if it is already open) or wait until it opens.
# Return the earliest possible time at which the tourist can finish both rides.

 

# Example 1:

# Input: landStartTime = [2,8], landDuration = [4,1], waterStartTime = [6], waterDuration = [3]

# Output: 9

class Solution:
    def earliestFinishTime(
        self,
        landStartTime: List[int],
        landDuration: List[int],
        waterStartTime: List[int],
        waterDuration: List[int]
    ) -> int:
        ans = float('inf')

        for i in range(len(landStartTime)):
            for j in range(len(waterStartTime)):
                # --- Option A: land ride first, then water ---
                land_finish  = landStartTime[i] + landDuration[i]
                #this max works gbecause if land is like
                #starts 4 and ends in 5mins
                #even when water start is available at 6
                #since 6 is between 4-9, we just take max first
                #which is 9 because needs to complete land first
                #then we add the waterduration
                water_start  = max(land_finish, waterStartTime[j])
                water_finish = water_start + waterDuration[j]
                ans = min(ans, water_finish)

                # --- Option B: water ride first, then land ---
                water_finish2 = waterStartTime[j] + waterDuration[j]
                land_start    = max(water_finish2, landStartTime[i])
                land_finish2  = land_start + landDuration[i]
                ans = min(ans, land_finish2)

        return ans