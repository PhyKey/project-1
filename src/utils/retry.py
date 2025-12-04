import time
from functools import wraps

def retry(times=3, delay=1, backoff=2):
    """A decorator for retrying a function call with exponential backoff.

    Args:
        times (int): Number of attempts.
        delay (int): Initial delay between attempts in seconds.
        backoff (int): Backoff multiplier per attemp.

    Returns:
        function: The decorated function with retry logic.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            _delay = delay
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == times:
                        raise
                    time.sleep(_delay)
                    _delay *= backoff
            return None
        return wrapper
    return decorator