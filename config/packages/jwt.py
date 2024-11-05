from datetime import timedelta
from decouple import confign as env_config

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(
        minutes=env_config("ACCESS_TOKEN_LIFETIME", cast=int, default=15)
    ),
    "REFRESH_TOKEN_LIFETIME": timedelta(
        days=env_config("REFRESH_TOKEN_LIFETIME", cast=int, default=1)
    ),
    "UPDATE_LAST_LOGIN": True,
    "ALGORITHM": env_config("JWT_ALGORITHM", cast=str, default="HS256"),
}
