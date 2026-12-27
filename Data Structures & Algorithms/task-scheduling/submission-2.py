class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq=Counter(tasks).values()
        m=max(freq)
        return max(len(tasks),(m-1)*(n+1)+list(freq).count(m))