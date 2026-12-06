
# SaludVida - Sistema de Gestion Documental

## 1. Descripcion del proyecto

SaludVida es un proyecto academico desarrollado para implementar
un sistema de gestion y consulta de documentos administrativos.

El proyecto utiliza una arquitectura con frontend, API REST y
servidor web Nginx, integrados mediante Docker Compose.

## 2. Tecnologias utilizadas

- Python 3.12
- Flask 3.1.2
- Pytest 8.4.2
- Docker
- Docker Compose
- Nginx
- HTML5
- CSS3
- Git y GitHub
- GitHub Actions

## 3. Estructura del proyecto

- .github/workflows/: automatizacion CI.
- api/: aplicacion backend y pruebas.
- config/: configuracion de Nginx.
- evidencias/: capturas del desarrollo.
- frontend/: interfaz web.
- compose.yaml: configuracion de servicios Docker.

## 4. Ejecucion del proyecto

Requisitos:
- Docker Desktop.
- Docker Compose.

Desde la carpeta principal ejecutar:

```bash
docker compose -f compose.yaml up -d --build
```

Abrir en el navegador:

http://localhost:8080

Para detener los servicios:

```bash
docker compose -f compose.yaml down
```

## 5. API REST

La API dispone de los siguientes endpoints:

- GET /health: verifica el estado de la API.
- GET /api/documentos: consulta el catalogo de documentos.

## 6. Pruebas automatizadas

Las pruebas se desarrollan utilizando Pytest.

Para ejecutarlas desde la carpeta api:

```bash
python -m pytest tests/ -v
```

Se verifican:
- Estado de funcionamiento de la API.
- Consulta del catalogo de documentos.

## 7. Integracion continua

Se implemento GitHub Actions mediante el archivo:

.github/workflows/ci-pipeline.yml

El pipeline contempla:
1. Descarga del codigo.
2. Configuracion de Python.
3. Instalacion de dependencias.
4. Validacion de Docker Compose.
5. Descarga de imagen Nginx.
6. Construccion de la imagen de la API.
7. Ejecucion de pruebas automatizadas.
8. Despliegue simulado.

## 8. Resultados

La ejecucion del pipeline finalizo correctamente.

Las dos pruebas automatizadas fueron aprobadas:
- test_health: PASSED.
- test_listar_documentos: PASSED.

La validacion de Docker Compose, la construccion de la API
y el despliegue simulado finalizaron correctamente.

## 9. Autor

Sebastian Radonich

Carrera: Ingenieria en Informatica

Institucion: IACC

Asignatura: DevOps
