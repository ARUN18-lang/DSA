import threading
from queue import Queue
import time

class MessageQueue:
    def __init__(self):
        self._queue = Queue()
    
    def send_message(self, message):
        print(f'sending : {message}')
        self._queue.put(message)
    
    def receive_message(self):
        message = self._queue.get()
        print(f"received: {message}")
        return message
    
def producer(mq: MessageQueue):
    for i in range(5):
        mq.send_message(f"order #{i}")
        time.sleep(0.5)
    
def consumer(mq: MessageQueue):
    while True:
        mq.receive_message()
        time.sleep(1)

    
if __name__ == "__main__":
    mq = MessageQueue()
    threading.Thread(target=producer, args=(mq, ), daemon=True).start()
    threading.Thread(target=consumer, args=(mq, ), daemon=True).start()

    time.sleep(6)
