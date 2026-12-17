from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()


class NameRequest(BaseModel):
    model_config = {"extra": "forbid"}

    name: str


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(status_code=400, content={"detail": "Bad Request"})


@app.post("/")
async def hello(body: NameRequest):
    return {"message": f"Hello, {body.name}"}


@app.api_route(
    "/",
    methods=["GET", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"],
)
async def method_not_allowed():
    return JSONResponse(status_code=400, content={"detail": "Bad Request"})
