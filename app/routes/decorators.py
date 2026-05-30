from functools import wraps

from fastapi import HTTPException
from pymongo.errors import DuplicateKeyError


def avoid_duplicates(func):
    @wraps(func)
    async def wrapper(*args, **kwargs):
        try:
            return await func(*args, **kwargs)

        except DuplicateKeyError:
            raise HTTPException(
                status_code=409,
                detail="Resource already exists"
            )

    return wrapper
