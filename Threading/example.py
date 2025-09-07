import threading
import time

def task(name, delay):
    for i in range(3):
        print(f"{name} is running...step {i+1}")
        time.sleep(delay)
    
t1 = threading.Thread(target=task, args=('Thread A', 1))
t2 = threading.Thread(target=task, args=('Thread B', 0.5))

t1.start()
t2.start()

t1.join()
t2.join()

print('all threads done.')