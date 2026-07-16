import time

class CircuitBreaker:
    def __init__(self, max_failures: int = 5, timeout: int = 60):
        self.failures = 0
        self.max_failures = max_failures
        self.timeout = timeout
        self.is_open = False
        
    def allow_request(self):
        if self.is_open:
            return False
        return True
    
    def failures(self):
        self.failures += 1
        if self.failures >= self.max_failures:
            self.is_open = True
            time.sleep(self.timeout)
            self.failures = 0
        return False
    
    def success(self):
        self.failures = 0