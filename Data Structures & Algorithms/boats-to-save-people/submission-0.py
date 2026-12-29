class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people.sort()
        left = 0 
        right = len(people)-1
        counter = 0 
        while left <= right:
            if people[left] == limit:
                counter = counter +1
                left = left + 1
            elif people[right] == limit:
                counter = counter +1
                right = right - 1
            elif people[left]+people[right] <= limit:
                counter = counter + 1
                left = left + 1
                right = right - 1
            elif people[left]+people[right] > limit:
                right = right - 1
                counter = counter + 1
        return counter