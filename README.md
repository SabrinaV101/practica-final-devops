# Practica Final DevOps - CI/CD con GitHub Actions

Aplicacion web "Hola Mundo" en Python (Flask) con prueba unitaria, Docker y despliegue automatico.

## Archivos

| Archivo | Para que sirve |
|---|---|
| `app.py` | La aplicacion web (rutas `/` y `/saludo`) |
| `test_app.py` | Pruebas unitarias con pytest |
| `requirements.txt` | Dependencias de la aplicacion |
| `Dockerfile` | Instrucciones para ejecutar la aplicacion en Docker |
| `.github/workflows/ci-cd.yml` | Pipeline de GitHub Actions |

## Que hace el pipeline en cada push a `main`

1. **Instala dependencias** (`pip install -r requirements.txt pytest`).
2. **Ejecuta la prueba unitaria** (`pytest -v`). Si falla, el pipeline se detiene y no se publica nada.
3. **Construye la imagen Docker y la sube a Docker Hub** (etiquetas `latest` y el SHA del commit, para amd64 y arm64).
4. **Publica la aplicacion en produccion** pidiendo a Render que despliegue la imagen nueva.

## Ejecutar en local con Docker

```
docker build -t practica-final-devops .
docker run --rm -p 5000:5000 practica-final-devops
```

Luego abrir http://localhost:5000
