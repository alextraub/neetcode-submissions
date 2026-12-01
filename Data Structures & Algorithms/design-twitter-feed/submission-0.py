class Twitter:

    def __init__(self):
        self.following = collections.defaultdict(set)
        self.tweets = collections.defaultdict(list)
        self.counter = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.counter, tweetId))
        self.counter -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        feed = []
        minHeap = []

        for uId in self.following[userId] | {userId}:
            if uId not in self.tweets:
                continue
            
            idx = len(self.tweets[uId]) - 1
            count, tweetId = self.tweets[uId][idx]

            minHeap.append((count, tweetId, uId, idx - 1))
        
        heapq.heapify(minHeap)

        while minHeap and len(feed) < 10:
            _, tweetId, uId, prevTweetIdx = heapq.heappop(minHeap)
            feed.append(tweetId)

            if prevTweetIdx >= 0:
                count, prevTweetId = self.tweets[uId][prevTweetIdx]
                heapq.heappush(minHeap, (count, prevTweetId, uId, prevTweetIdx - 1))

        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId and followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)
