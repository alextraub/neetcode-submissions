MAX_FEED_SIZE = 10

# 1: (0, 10)
# 2: (0, 20)

class Twitter:
    def __init__(self):
        self.time = 0
        self.following = defaultdict(set)
        self.followers = defaultdict(set)
        self.tweets = defaultdict(list)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []

        feedUsers = list(self.following[userId]) + [userId]
        for feedUserId in feedUsers:
            for t, tweet_id in reversed(self.tweets[feedUserId]):
                if len(heap) < MAX_FEED_SIZE:
                    heapq.heappush(heap, (t, tweet_id))
                    continue
                
                if heap[0][0] > t:
                    break
                
                heapq.heappop(heap)
                heapq.heappush(heap, (t, tweet_id))

        feed = deque()
        while heap:
            _, tweetId = heapq.heappop(heap)
            feed.appendleft(tweetId)
        
        return list(feed)
        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return
        self.followers[followeeId].add(followerId)
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return
        if followerId in self.followers[followeeId]:
            self.followers[followeeId].remove(followerId)
        if followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)
