from http import HTTPStatus

from fastapi.testclient import TestClient

from src.first_project_fastapi.app import app


def test_root_deve_retornar_ok_e_ola_mundo():
    client = TestClient(app)  # Arrange

    response = client.get("/")  # Act

    assert response.status_code == HTTPStatus.OK  # Assert
    assert response.json() == {"message": "Olá Mundo!"}  # Assert


def test_hello_deve_retornar_html():
    client = TestClient(app)  # Arrange
    esperado = """<h1>olá mundo</h1>"""  # Arrange

    response = client.get("/hello")  # Act

    assert response.status_code == HTTPStatus.OK  # Assert
    assert response.text == esperado  # Assert
