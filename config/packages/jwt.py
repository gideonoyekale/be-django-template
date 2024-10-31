from datetime import timedelta
from decouple import config

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=config("ACCESS_TOKEN_LIFETIME", cast=int, default=15)),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=config("REFRESH_TOKEN_LIFETIME", cast=int, default=1)),
    "UPDATE_LAST_LOGIN": True,
    "ALGORITHM": "HS256",
}