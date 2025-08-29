import sqlite3
from pydantic import BaseModel
from fastapi import FastAPI

class Data(BaseModel):
    forename: str
    surname: str
    score: int

app = FastAPI()

@app.post("/recordscore/")
async def recordscore(data: Data):
    con = sqlite3.connect("data.db")
    cur = con.cursor()
    cur.execute("INSERT INTO games VALUES (?,?,?)", data.forename, data.surname, data.score)
    con.commit()
    con.close()