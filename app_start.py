import subprocess
import time

processes = []

files = [
    "producer.py",
    "consumer_filter.py",
    "scoring_consumer.py"
]

try:
    for f in files:
        print(f" Starting {f}")
        p = subprocess.Popen(["python", f])
        processes.append(p)
        time.sleep(1)

    for p in processes:
        p.wait()

except KeyboardInterrupt:
    print("\n Stopping all processes...")
    for p in processes:
        p.terminate()