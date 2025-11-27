import logging
import logging.config

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {message}',
            'style': '{',
        },
        'simple': {
            'format': '{levelname} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': 'error.log',
            'formatter': 'verbose',
        },
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'simple',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file', 'console'],
            'level': 'ERROR',
            'propagate': True,
        },
        'xero_api': {
            'handlers': ['file'],
            'level': 'INFO',
            'propagate': False,
        },
        'expense_creation': {
            'handlers': ['file'],
            'level': 'INFO',
            'propagate': False,
        },
        'task_addition': {
            'handlers': ['file'],
            'level': 'INFO',
            'propagate': False,
        },
    },
}