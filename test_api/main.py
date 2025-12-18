from fastapi import FastAPI,Form,Request,Cookie
from fastapi.responses import HTMLResponse,RedirectResponse
from models import create_table
from fastapi.staticfiles import StaticFiles
from passlib.context import CryptContext
from database import get_db

app=FastAPI()
pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")
app.mount("/static",StaticFiles(directory="Frontend"),name="static")
@app.on_event("startup")
def startup():
    create_table()


def hash_password(password:str):
    return pwd_context.hash(password)
def verify_password(password:str,hashed:str):
    return pwd_context.verify(password,hashed)

from redis import r
from uuid import uuid4


@app.get("/",response_class=HTMLResponse)
def register_page():
    with open("Frontend/index.html","r") as f:
        return f.read()
    
@app.post("/register")
def register(
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...)
):
    establish = get_db()
    cursor = establish.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, email, hash_password) VALUES (?, ?, ?)",
            (username, email, hash_password(password))
        )
        establish.commit()
    except:
        establish.close()
        return RedirectResponse("/login", status_code=302)

    establish.close()
    return RedirectResponse("/login", status_code=302)
@app.get("/login", response_class=HTMLResponse)
@app.post("/login")
def login(username: str = Form(...), password: str = Form(...)):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT hash_password FROM users WHERE username = ?",
        (username,)
    )
    user = cursor.fetchone()
    conn.close()

    if user and verify_password(password, user["hash_password"]):
        # ✅ Create session token
        session_token = str(uuid4())
        r.set(session_token, username, ex=3600)  # Expires in 1 hour

        response = RedirectResponse("/home", status_code=302)
        response.set_cookie(key="session_token", value=session_token, httponly=True)
        return response

    return RedirectResponse("/login", status_code=302)
