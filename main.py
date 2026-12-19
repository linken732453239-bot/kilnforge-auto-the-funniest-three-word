import random

LINES = [
    "It's just restarting.",
    "We rolled back.",
    "Cache poisoned.",
    "Disk caught fire.",
    "DNS is lying.",
    "Oops. Deployed.",
    "Logs are missing.",
    "It's not down.",
    "We are paged.",
    "Redis wept.",
]

if __name__ == "__main__":
    print(random.choice(LINES))
