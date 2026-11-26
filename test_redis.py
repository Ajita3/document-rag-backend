
from app.services.memory import test_redis_connection

if test_redis_connection():
    print("Redis connection successful!")
