import os
import time
from config.packages.celery.config import BackgroundTaskHandler


CELERY_BROKER_URL = os.getenv("CELERY_BROKER_URL",'redis://localhost:6379/0')
CELERY_RESULT_BACKEND = os.getenv("CELERY_BROKER_URL",'redis://localhost:6379/0')
CELERY_TASK_SERIALIZER = 'json'
CELERY_RESULT_SERIALIZER = 'json'
CELERY_ACCEPT_CONTENT = ['json']
CELERY_TASK_TRACK_STARTED = True
CELERY_TASK_TIME_LIMIT = 30 * 60  # 30 minutes

CELERY_CONFIG = {
  'broker_url': CELERY_BROKER_URL,
  'result_backend': CELERY_RESULT_BACKEND,
  'task_serializer': CELERY_TASK_SERIALIZER,
  'result_serializer': CELERY_RESULT_SERIALIZER,
  'accept_content': CELERY_ACCEPT_CONTENT,
  'task_track_started': CELERY_TASK_TRACK_STARTED,
  'task_time_limit': CELERY_TASK_TIME_LIMIT,
}

background_task = BackgroundTaskHandler(max_retries=3)

def sample_task():
    print("Sample task")
    time.sleep(5)




background_task.add_task(sample_task)
  