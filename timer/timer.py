import time
class Timer:
    pass
class Timer:
    def start(self, seconds):
        while seconds > 0:
            print(f"Time left: {seconds} seconds")
            time.sleep(1)
            seconds -= 1
        print("⏰ Time's up!")
