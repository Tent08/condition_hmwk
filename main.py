import threading, random, time

condition = threading.Condition()
done_workers = 0
val_status = None

def producer():
    global val_status
    while done_workers != 3:
        with condition:
            time.sleep(3)
            val_status = random.choice(["load", "process", "shutdown"])
            condition.notify()

def worker1():
    global done_workers
    while True:
        condition.acquire()
        condition.wait()
        print("worker1")
        print(f"Worker 1: {val_status}")
        if val_status == "shutdown":
            done_workers+=1
            condition.release()
            break
        condition.release()

def worker2():
    global done_workers
    while True:
        condition.acquire()
        condition.wait()
        print("worker2")
        print(f"Worker 2: {val_status}")
        if val_status == "shutdown":
            done_workers+=1
            condition.release()
            break
        condition.release()

def worker3():
    global done_workers
    while True:
        condition.acquire()
        condition.wait()
        print("worker3")
        print(f"Worker 3: {val_status}")
        if val_status == "shutdown":
            done_workers+=1
            condition.release()
            break
        condition.release()

threading.Thread(target=producer).start()
threading.Thread(target=worker1).start()
threading.Thread(target=worker2).start()
threading.Thread(target=worker3).start()