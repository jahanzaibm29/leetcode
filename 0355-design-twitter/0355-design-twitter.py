class Twitter:


    def __init__(self):
        self.tweets={}
        self.follows={}
        self.timestamp=1
        pass

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets.setdefault(userId,[]).append((self.timestamp,tweetId))
        self.timestamp+=1
        

    def getNewsFeed(self, userId: int) -> list[int]:
        idstocheck=list(self.follows.get(userId,set()))+[userId]
        maxtime=self.timestamp
        combined=[]

        for idd in idstocheck:
            combined = combined + self.tweets.get(idd,[])
        combined.sort(reverse=True)
        print(combined)
        res=[]
        for time,tweetId in combined:
            if len(res)<10:
                res.append(tweetId)
            else:
                break
        return res        

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows.setdefault(followerId,set()).add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follows.get(followerId, set()).discard(followeeId)

        


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)
