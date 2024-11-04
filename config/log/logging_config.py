import os
from datetime import datetime
import logging
from logging.handlers import TimedRotatingFileHandler, RotatingFileHandler

# Get the base directory of the project
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Create logs directory if it doesn't exist
LOGS_DIR = os.path.join(BASE_DIR, 'logs')
try:
    os.makedirs(LOGS_DIR, exist_ok=True)
except OSError as e:
    print(f"Error creating logs directory: {e}")

# Generate log filename with timestamp
LOG_FILENAME = os.path.join(LOGS_DIR, 'django.log')

# Define the logging configuration
LOGGING = {
    'version': 1,  # Version of the logging configuration schema
    'disable_existing_loggers': False,  # Whether to disable existing loggers
    'formatters': {  # Define the format of the log messages
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
        'simple': {
            'format': '{levelname} {message}',
            'style': '{',
        },
        'detailed': {
            'format': (
                '------------------------\n'
                'Timestamp: {asctime}\n'
                'Level: {levelname}\n'
                'Module: {module}\n'
                'Function: {funcName}\n'
                'Line: {lineno}\n'
                'Message: {message}\n'
                '------------------------'
            ),
            'style': '{',
        },
    },
    'filters': {  # Define filters to control which log records are passed to the handlers
        'require_debug_true': {
            '()': 'django.utils.log.RequireDebugTrue',
        },
        'require_debug_false': {
            '()': 'django.utils.log.RequireDebugFalse',
        },
    },
    'handlers': {  # Define handlers to determine what happens to log records
        'console': {
            'level': 'DEBUG',
            'filters': ['require_debug_true'],
            'class': 'logging.StreamHandler',
            'formatter': 'simple',
        },
        'file': {
            'level': 'INFO',
            'class': 'logging.handlers.TimedRotatingFileHandler',
            'filename': LOG_FILENAME,
            'when': 'midnight',
            'backupCount': 7,
            'formatter': 'detailed',
        },
        'rotating_file': {
            'level': 'INFO',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': LOG_FILENAME,
            'maxBytes': 1024*1024*5,  # 5 MB
            'backupCount': 5,
            'formatter': 'detailed',
        },
        'mail_admins': {
            'level': 'ERROR',
            'filters': ['require_debug_false'],
            'class': 'django.utils.log.AdminEmailHandler',
            'formatter': 'verbose',
        },
        'null': {
            'class': 'logging.NullHandler',
        },
    },
    'loggers': {  # Define loggers to configure the log levels and handlers for different parts of the application
        'django': {
            'handlers': ['console', 'file'],
            'level': 'INFO',
            'propagate': True,
        },
        'django.server': {
            'handlers': ['console', 'file'],
            'level': 'INFO',
            'propagate': False,
        },
        'django.request': {
            'handlers': ['mail_admins', 'file'],
            'level': 'ERROR',
            'propagate': False,
        },
        'django.db.backends': {
            'handlers': ['console', 'file'],
            'level': 'WARNING',
            'propagate': False,
        },
        'api': { 
            'handlers': ['console', 'file'],
            'level': 'INFO',
        },
        '': {  
            'handlers': ['null'],
            'level': 'DEBUG',
        },
    },
}