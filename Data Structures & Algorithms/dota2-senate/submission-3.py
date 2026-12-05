class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        r_cnt, d_cnt = 0, 0
        q = deque()
        for s in senate:
            if s == "R":
                r_cnt += 1
            else:
                d_cnt += 1
            q.append(s)
        r_banned_cnt, d_banned_cnt = 0, 0
        while r_cnt and d_cnt:
            s = q.popleft()
            if s == "R":
                if r_banned_cnt > 0:
                    r_banned_cnt -= 1
                    r_cnt -= 1
                else:
                    d_banned_cnt += 1
                    q.append(s)
            else:
                if d_banned_cnt > 0:
                    d_banned_cnt -= 1
                    d_cnt -= 1
                else:
                    r_banned_cnt += 1
                    q.append(s)

        return "Radiant" if r_cnt else "Dire"