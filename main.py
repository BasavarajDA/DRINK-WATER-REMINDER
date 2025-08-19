
import time
from plyer import notification
while True:
    print("Please sip some water")
    notification.notify(
        title="Time to hydrate!",
        message="You need to drink some water.",
        timeout=10 # The notification will stay on screen for 10 seconds.
    )
    time.sleep(1800) # Wait for 30 minutes (1800 seconds) before the next notification