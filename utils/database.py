import os
from sqlalchemy import create_engine




user_id = os.getenv("USER_ID")
password = os.getenv("DB_PASSWORD")
host = f"{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"
# host = "localhost:3307/ex260310" # ip:port/DB (DB는 생략 가능)

db_info = f"mysql+pymysql://{user_id}:{password}@{host}"
engine = create_engine(db_info, connect_args={})
print(engine)