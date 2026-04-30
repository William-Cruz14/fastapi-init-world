from http import HTTPStatus

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from .schemas import Message

app = FastAPI()


@app.get("/", status_code=HTTPStatus.OK, response_model=Message)
def read_root():
    return {"message": "Olá Mundo!"}


@app.get("/hello", status_code=HTTPStatus.OK, response_class=HTMLResponse)
def read_hello():
    return """<h1>olá mundo</h1>"""
