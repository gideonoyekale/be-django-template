# BackgroundTaskHandler Usage

## Introduction

The `BackgroundTaskHandler` class provides a simple and extensible system for handling heavy tasks in the background. It allows tasks to be added to a queue and processed asynchronously, with support for retries and logging.

## Installation

To use the `BackgroundTaskHandler`, import it from the `config.packages.celery` module:

```python
from config.packages.celery import BackgroundTaskHandler
```

## Usage

1. **Define a task function**:
   Define a function that you want to run in the background:

   ```python
   def do_something():
       # Do some heavy work
       time.sleep(10)
   ```

2. **Create a BackgroundTaskHandler instance**:
   Create an instance of the `BackgroundTaskHandler` with the desired configuration:

   ```python
   handler = BackgroundTaskHandler(max_workers=4, max_retries=3, retry_delay=60)
   ```

   The configuration parameters are:
   - `max_workers`: The maximum number of worker threads to use (default: 4).
   - `max_retries`: The maximum number of times to retry a failed task (default: 3).
   - `retry_delay`: The delay (in seconds) between retries (default: 60).

3. **Add a task to the queue**:
   Add your task function to the background task queue:

   ```python
   handler.add_task(do_something)
   ```

That's it! The `BackgroundTaskHandler` will execute the task asynchronously, and handle any failures with retries.

## Example

Here's a complete example of using the `BackgroundTaskHandler`:

```python
from config.packages.celery import BackgroundTaskHandler

def sample_task():
    print("Sample task")
    time.sleep(5)

handler = BackgroundTaskHandler()
handler.add_task(sample_task)
```

In this example, the `sample_task` function will be executed in the background, with the `BackgroundTaskHandler` handling the asynchronous execution and any failures.

## Customization

You can customize the behavior of the `BackgroundTaskHandler` by adjusting the configuration parameters when creating the instance:

```python
handler = BackgroundTaskHandler(max_workers=8, max_retries=5, retry_delay=120)
```

This will create a `BackgroundTaskHandler` instance with 8 worker threads, a maximum of 5 retries, and a 120-second delay between retries.