# pip install sqlalchemy
# sqlalchemy: python에서 RDBMS 연결 패키지
# pip install pymysql
from sqlalchemy import create_engine, text

user_id = "dev"
password = "1234"
host = "localhost:3307/ex260310"
db_info = f"mysql+pymysql://{user_id}:{password}@{host}"

engine = create_engine(db_info, connect_args={})

conn = engine.connect()
# conn.execute(sql구문)

conn.execute("SELECT * FROM posts") # 오류
rows = conn.execute(text("SELECT * FROM posts")) # sql데이터 가져오기
rows.fetchall() #함수써서 가져오기

import pandas as pd

# 판다스 이용해서 sql 읽어오는 방법
df = pd.read_sql(
    text("SELECT * FROM posts"),
    conn)

# 날짜같은 경우 오류 뜰수 있어서 str로 타입변환후 사용
df["created_at"] = df["created_at"].astype(str)
df["updated_at"] = df["updated_at"].astype(str)

# 프론트로 넘길때는 딕셔너리로 바꿔야함
df.to_dict(orient="records")

# DB는 동시에 사용할 수 있는 연결 수가 제한 되어 있어서
# 사용후에는 close로 연결을 끊어줘야함
conn.close()


df = None
# 까먹을 수 있으니 with구문 사용
with engine.connect() as conn:
    #들여쓰기 끝나면 알아서 끊어줌
    df = pd.read_sql(
        text("SELECT * FROM posts"),
        conn)
    

# begin
# with engine.begin() as conn:
    # sql query1
    # sql query2 오류 발생
    # sql query3
    # 중간에 오류 발생시 SQL query 1,2,3 모두를 취소(롤백)
    

with engine.connect() as conn:
    # sql 인젝션 : 의도적으로 sql 구문을 수정해서 데이터를 탈취하는 해킹 기법
    # where을 사용 시
    #
    # f"SELECT * FROM posts where post_id = {num}"
    # where 1 = 1 (무조건 true) & 다른 데이터 추출 sql 추가로 기재 해서 데이터 탈취
    # 데이터 탈취하는 형태
    # 오답
    num = 3
    df = pd.read_sql(
        text(f"SELECT * FROM posts where post_id = {num}"),
        conn)
    # sql 인젝션이 방지
    num = 3
    # :변수명 -> 바인드 함수 형태로 기재하면 sql인젝션이 방지됨
    df = pd.read_sql(
        text("SELECT * FROM posts where post_id = :num"),
        conn, {"num": num})
    
# 이형태로 불러온 경우 sql인젝션 방지 방법
with engine.connect() as conn:
    num = 1
    row = conn.execute(
        text("SELECT * FROM posts where post_id = :num"),
        {"num":num})
row.fetchall()
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    