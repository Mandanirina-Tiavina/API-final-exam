from typing import List

from pydantic import BaseModel
from starlette.responses import Response, JSONResponse
from fastapi import FastAPI
app = FastAPI()

class phone(BaseModel):
    id: str
    brand: str
    model: str
    characteristics: object

disponible_phone: List[phone] = []

def serialized_posts():
    phone_converted = []
    for posts in disponible_phone:
        phone_converted.append(posts.model_dump())
    return phone_converted;

@app.get("/health")
def is_heath_ok():
    return Response(content="ok",media_type="text/plain" , status_code=200);

@app.post("/phones")
def new_phone(phone: phone):

    return serialized_posts()

@app.get("/phones")
def get_phones():
    return JSONResponse(status_code=201);

@app.get("/phones/{id}")
def get_phone(id: int):
    return JSONResponse(status_code=200);