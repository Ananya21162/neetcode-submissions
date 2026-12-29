class TimeMap:

    def __init__(self):
        self.map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.map:
            self.map[key] = []
        self.map[key].append([value,timestamp])

    def get(self, key: str, timestamp: int) -> str:
        if key in self.map:
            res, val = "", self.map[key]
            i, j = 0, len(val)- 1
            # find max timestamp 
            while i <= j:
                mid = i + (j-i)//2
                if val[mid][1] <= timestamp:
                    res = val[mid][0]
                    i = mid + 1
                else:
                    j = mid - 1
                
            return res
        else: 
            return ""
            
            
