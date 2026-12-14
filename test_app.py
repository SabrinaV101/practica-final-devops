from app import app


def test_pagina_principal_dice_hola_mundo():
    cliente = app.test_client()
    respuesta = cliente.get("/")
    assert respuesta.status_code == 200
    assert "Hola Mundo" in respuesta.get_data(as_text=True)


def test_ruta_saludo_responde():
    cliente = app.test_client()
    respuesta = cliente.get("/saludo")
    assert respuesta.status_code == 200
    assert "Bienvenido" in respuesta.get_data(as_text=True)


def test_ruta_que_no_existe_da_404():
    cliente = app.test_client()
    respuesta = cliente.get("/no-existe")
    assert respuesta.status_code == 404
