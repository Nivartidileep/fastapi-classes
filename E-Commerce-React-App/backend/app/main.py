from fastapi import FastAPI, Request
from fastapi.exception_handlers import request_validation_exception_handler
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from database import Database
from routers import auth

app = FastAPI(title="ShopEase API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],  # add "Authorization" when you use JWT
)

app.include_router(auth.router)


@app.exception_handler(RequestValidationError)
async def validation_error(request: Request, exc: RequestValidationError):
    # Return only loc/msg/type so submitted values (like passwords) are not echoed back
    if request.method == "POST" and request.url.path == "/auth/register":
        detail = [
            {"loc": e["loc"], "msg": e["msg"], "type": e["type"]}
            for e in exc.errors()
        ]
        return JSONResponse(status_code=422, content={"detail": detail})

    return await request_validation_exception_handler(request, exc)


@app.get("/health/db")
def database_health(db: Database):
    cursor = db.cursor()
    try:
        cursor.execute("SELECT DATABASE()")
        (database_name,) = cursor.fetchone()
    finally:
        cursor.close()

    return {"database": database_name, "status": "DB Connected"}


@app.get("/test-db")
def test_db(db: Database):
    cursor = db.cursor()
    try:
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
    finally:
        cursor.close()

    return {"status": "Connected to MySQL", "result": result}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8005, reload=True)