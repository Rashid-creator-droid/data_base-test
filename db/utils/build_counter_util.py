class BuildCounter:
    def __init__(self):
        self.current = 0

    def next(self) -> int:
        self.current += 1
        return self.current
