# Logging Configuration

This document describes the logging configuration for the Django project.

## Directory Structure

- **BASE_DIR**: The base directory of the project.
- **LOGS_DIR**: The directory where log files are stored. It is created if it does not exist.

## Log Filename

- **LOG_FILENAME**: The name of the log file, which includes a timestamp.

## Logging Configuration

The logging configuration is defined in the `LOGGING` dictionary.

### Version

- **version**: The version of the logging configuration schema.

### Disable Existing Loggers

- **disable_existing_loggers**: Whether to disable existing loggers.

### Formatters

Formatters define the format of the log messages.

- **verbose**: Includes level, timestamp, module, process ID, thread ID, and message.
- **simple**: Includes level and message.
- **detailed**: Includes a detailed format with timestamp, level, module, function, line number, and message.

### Filters

Filters control which log records are passed to the handlers.

- **require_debug_true**: Only passes log records when `DEBUG` is `True`.
- **require_debug_false**: Only passes log records when `DEBUG` is `False`.

### Handlers

Handlers determine what happens to log records.

- **console**: Outputs log records to the console. Uses the `simple` formatter.
- **file**: Writes log records to a file, rotating at midnight. Uses the `detailed` formatter.
- **rotating_file**: Writes log records to a file, rotating when the file reaches 5 MB. Uses the `detailed` formatter.
- **mail_admins**: Sends an email to admins on `ERROR` level log records. Uses the `verbose` formatter.
- **null**: Ignores log records.

### Loggers

Loggers configure the log levels and handlers for different parts of the application.

- **django**: Logs messages from the Django framework. Uses `console` and `file` handlers.
- **django.server**: Logs messages from the Django server. Uses `console` and `file` handlers.
- **django.request**: Logs messages from Django requests. Uses `mail_admins` and `file` handlers.
- **django.db.backends**: Logs messages from Django database backends. Uses `console` and `file` handlers.
- **api**: Logs messages from the API. Uses `console` and `file` handlers.
- **root logger**: Uses the `null` handler and logs all messages at the `DEBUG` level.

## How to Use

To use this logging configuration in your Django project, follow these steps:

1. Ensure that the `logging_config.py` file is correctly placed in your project directory.
2. Import the logging configuration in your Django settings file (usually `settings.py`).

import logging
logger = logging.getLogger('api')
# Usage examples
logger.info('API endpoint accessed')
logger.error('Error processing request', exc_info=True)
logger.debug('Debug information')