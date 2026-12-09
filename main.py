import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict

app = FastAPI(title="User Auth API", description="یک API ساده برای مدیریت کاربران", version="1.0.0")

fake_db: Dict[str, dict] = {}

class UserCreate(BaseModel):
    username: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

@app.get("/")
def read_root():
    return {"message": "به API مدیریت کاربران خوش آمدید!"}

@app.post("/register")
def register_user(user: UserCreate):
    if user.username in fake_db:
        raise HTTPException(status_code=400, detail="این نام کاربری قبلا ثبت شده است.")
    fake_db[user.username] = {"password": user.password, "is_active": True}
    return {"message": "کاربر با موفقیت ثبت‌نام شد.", "user": user.username}

@app.post("/login")
def login_user(user: UserLogin):
    if user.username not in fake_db:
        raise HTTPException(status_code=404, detail="کاربر پیدا نشد.")
    if fake_db[user.username]["password"] != user.password:
        raise HTTPException(status_code=401, detail="رمز عبور اشتباه است.")
    return {"message": "ورود موفقیت‌آمیز بود.", "access_token": "fake-jwt-token-12345"}

@app.get("/users")
def get_all_users():
    return {"total_users": len(fake_db), "usernames": list(fake_db.keys())}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
