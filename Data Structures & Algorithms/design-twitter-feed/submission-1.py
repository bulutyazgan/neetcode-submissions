class Twitter:

    def __init__(self):
        self.follows = defaultdict(set)
        self.posts = defaultdict(list)
        self.time = 0
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.posts[userId].append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        maxHeap = []

        self.follows[userId].add(userId)
        for followeeId in self.follows[userId]:
            if followeeId in self.posts:
                index = len(self.posts[followeeId]) - 1
                time, tweetId = self.posts[followeeId][index]
                heapq.heappush(maxHeap, [-time, tweetId, followeeId, index - 1])
        
        while maxHeap and len(res) < 10:
            time, tweetId, followeeId, index = heapq.heappop(maxHeap)
            res.append(tweetId)
            if index >= 0:
                time, tweetId = self.posts[followeeId][index]
                heapq.heappush(maxHeap, [-time, tweetId, followeeId, index - 1])
        return res


    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.follows[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].discard(followeeId)