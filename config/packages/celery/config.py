import time
import logging
from threading import Thread
from queue import Queue

logger = logging.getLogger(__name__)

class BackgroundTaskHandler:
    """
    Extensible system for handling heavy tasks in the background.
    
    Allows tasks to be added to a queue and processed asynchronously.
    Supports retries and logging for each task.
    
    Usage:
        from background_task_handler import BackgroundTaskHandler
        
        def do_something():
            # Do some heavy work
            time.sleep(10)
            
        handler = BackgroundTaskHandler()
        handler.add_task(do_something)
    """
    
    def __init__(self, max_workers=4, max_retries=3, retry_delay=60):
        self.task_queue = Queue()
        self.max_workers = max_workers
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        
        self.threads = []
        self._start_workers()
    
    def _start_workers(self):
        """Start worker threads to process the task queue"""
        for _ in range(self.max_workers):
            thread = Thread(target=self._worker)
            thread.daemon = True
            thread.start()
            self.threads.append(thread)
    
    def _worker(self):
        """Worker thread that processes tasks from the queue"""
        while True:
            task, retries = self.task_queue.get()
            try:
                task()
            except Exception as e:
                retries += 1
                if retries <= self.max_retries:
                    logger.warning(f"Task failed, retrying ({retries}/{self.max_retries}): {e}")
                    self.task_queue.put((task, retries))
                    time.sleep(self.retry_delay)
                else:
                    logger.error(f"Task failed after {self.max_retries} retries: {e}")
            finally:
                self.task_queue.task_done()
    
    def add_task(self, task):
        """
        Add a task to the background queue.
        
        Args:
            task (callable): The task to be executed in the background.
        """
        self.task_queue.put((task, 0))