import uvicorn
from fastapi import FastAPI, status, Path
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
# DB 연결하는 부분
# pip install sqlalchemy 
# pip install pymysql
from sqlalchemy import text, create_engine
from dotenv import load_dotenv
load_dotenv()
import os
print(os.getenv("PATH"))
print(os.getenv("USER_ID")) 


# user_id = os.getenv("USER_ID")
# password = os.getenv("DB_PASSWORD")
# host = f"{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"
# # host = "localhost:3307/ex260310" # ip:port/DB (DB는 생략 가능)

# db_info = f"mysql+pymysql://{user_id}:{password}@{host}"
# engine = create_engine(db_info, connect_args={})
# print(engine)

from utils.database import engine

app = FastAPI()
app.add_middleware(
    # 허용할 호스트 주소:포트번호 기재
    CORSMiddleware, {"allow_orgins":["http://localhost:3000", "http://192.168.0.39:3000"], 
                     # 프론트앤드가 자바스크립트 코드 접근 간으한지 불가한지
                     "allow_credentials": True, #HTTPS
                     "allow_methods":["*"],
                     "allow_headers":["*"]
                     }
)
# [TODO]
# CORS 설정 필요
posts = [
    {"post_id":1,"title":"포스트 1", "content":"내용1"},
    {"post_id":2,"title":"포스트 2", "content":"내용2"},
    {"post_id":3,"title":"포스트 3", "content":"내용3"},
]
@app.get("/posts")
def get_posts():
    try:
        query = text(
            """
            SELECT post_id, title, content FROM posts
            """)
        # 첫번째 방법
        # with engine.connect() as conn:
        #     rows = conn.execute(query)
        #     posts = rows.fetchall()
        # 두번째 방법
        with engine.connect() as conn:
            import pandas as pd
            df = pd.read_sql(query, conn)
            posts = df.to_dict(orient="records")
        
        return JSONResponse(
            status_code=status.HTTP_200_OK, content={"data":posts})
    except Exception as e:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"error":str(e)})

@app.get("/posts/{post_id}")
def get_posts_by_id(post_id : int = Path(...)):
    try:
        query = text(
            """
            SELECT post_id, title, content FROM posts where post_id = :post_id 
            """)
        with engine.connect() as conn:
            import pandas as pd
            df = pd.read_sql(query, conn, params={"post_id" : post_id})
            posts = df.to_dict(orient="records")
        
        return JSONResponse(
            status_code=status.HTTP_200_OK, content={"data":posts})
    except Exception as e:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"error":str(e)})

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host = "0.0.0.0",
        port = 5000,
        reload=True
    )