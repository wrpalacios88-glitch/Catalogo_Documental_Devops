# Catálogo documental - Proyecto DevOps Semana 6

## 1. Descripción
Aplicación web local compuesta por un frontend Nginx y una API Python Flask. Permite visualizar un catálogo simulado, consultar categorías y verificar el estado de la API.

## 2. Arquitectura
- Frontend Nginx: expuesto en `http://localhost:8080` (mapeo 8080:80).
- API Flask: puerto interno 5000, sin publicación directa al equipo anfitrión.
- Nginx comunica con Flask usando el nombre DNS `api` dentro de la red `red-documentos`.
- Endpoints: `GET /health` y `GET /api/documentos`.
- Catálogo estático de cinco documentos ficticios; no utiliza base de datos ni volumen persistente.

## 3. Requisitos
Git, cuenta GitHub, Docker Desktop con Docker Compose, editor de código y navegador.

## 4. Instalación y configuración
1. Clonar el repositorio.
2. Entrar a la carpeta del proyecto.
3. Copiar `.env.example` a `.env` si se desea personalizar los valores. En PowerShell: `Copy-Item .env.example .env`.
4. No subir `.env`; está excluido mediante `.gitignore`. Solo se versiona `.env.example` con valores ficticios.

## 5. Publicación inicial en GitHub
```bash
git init
git add .
git commit -m "Estructura inicial del catalogo documental"
git branch -M main
git remote add origin URL_DE_TU_REPOSITORIO
git push -u origin main
```
Reemplazar `URL_DE_TU_REPOSITORIO` por la URL real del repositorio creado en GitHub.

## 6. Validación y ejecución
```bash
docker compose config
docker compose up -d --build
docker compose ps
```
Abrir `http://localhost:8080`.

## 7. Pruebas
```bash
cd api
pip install -r requirements.txt
python -m unittest discover -s tests -v
cd ..
```
Comprobación de API desde el navegador a través de Nginx:
- `http://localhost:8080/health`
- `http://localhost:8080/api/documentos`

La API no tiene puerto publicado en el host. El acceso anterior se enruta por Nginx.

## 8. Logs y detención
```bash
docker compose logs frontend
docker compose logs api
docker compose down
```

## 9. Integración continua
El workflow `.github/workflows/ci-pipeline.yml` se ejecuta ante `push` y `pull_request` hacia `main`. Ejecuta checkout, instalación de Python, pruebas unitarias, validación de Compose, build y despliegue simulado. El despliegue es demostrativo y no publica servicios externos.

## 10. Seguridad
- `.env.example` contiene únicamente valores ficticios.
- `.env` está excluido por `.gitignore`.
- La API no expone el puerto 5000 al host.
- El contenedor API ejecuta con usuario no privilegiado.
- Las imágenes no incorporan credenciales.

## 11. Evidencias requeridas
Agregar en `evidencias/` capturas propias de: estructura del proyecto; `docker compose config`; GitHub con commits; workflow exitoso y logs; `docker compose ps`; navegador mostrando el catálogo; endpoint `/health`; logs de frontend y API; y detención con `docker compose down`.

## 12. Mejoras futuras
Incorporar persistencia con base de datos, autenticación y autorización, pruebas de integración end-to-end, análisis automatizado de vulnerabilidades, etiquetado inmutable de imágenes y despliegue progresivo en un ambiente de pruebas.
