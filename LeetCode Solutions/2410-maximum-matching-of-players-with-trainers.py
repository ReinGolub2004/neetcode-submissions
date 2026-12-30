# 2410. Maximum Matching of Players With Trainers (Medium)
# https://leetcode.com/problems/maximum-matching-of-players-with-trainers/

class Solution:
    def matchPlayersAndTrainers(self, players: list[int], trainers: list[int]) -> int:
        #input: list of players where players[i] is ability of the i'th player
        #input: trainers[j] represents the training capacity of the jth trainer

        #players ability is less then or equal to the trainers capacity
        #players can be matched with at most one player

        #output: int representing maximum number of potential matchings between players and trainers

        #players = [4,7,9]

        #trainers = [8,2,5,8]

        #[9,7,4]

        #[2,5,8,8]

        players.sort(reverse=True)
        trainers.sort()
        count = 0
        for player in players:
            if not trainers:
                break
            if player > trainers[-1]:
                continue

            count += 1
            trainers.pop()

        return count
