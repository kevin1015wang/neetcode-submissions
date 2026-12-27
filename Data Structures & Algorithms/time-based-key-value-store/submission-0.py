class TimeMap:

    def __init__(self):
        self.times = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.times:
            self.times[key].append((timestamp, value))
        else:
            self.times[key] = [(timestamp, value)]

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.times:
            return ""

        low = 0
        high = len(self.times[key]) - 1

        candidate = ""

        time = self.times[key]

        while low <= high:
            mid = low + (high - low) // 2

            if time[mid][0] <= timestamp:
                low = mid + 1
                candidate = time[mid][1]
            else:
                high = mid - 1
        
        return candidate
