# Anuar Sierra

Systems engineer. Trabajo en la capa donde se conectan las piezas: redes, automatización de infraestructura y sistemas heterogéneos que hay que hacer que hablen bien entre sí.

Lo que más me interesa es el punto donde el problema deja de ser "escribir código" y pasa a ser "hacer que cinco cosas distintas funcionen juntas" — un router que se configura solo, tres motores de base de datos consultables desde uno, o una simulación con 50.000 partículas corriendo en la GPU.

---

## Focus

- Automatización de infraestructura — Ansible, GitHub Actions, Terraform
- Redes y datos programables — OpenFlow, Open vSwitch, Mininet, TCP/IP
- Integración de datos heterogéneos — Trino sobre PostgreSQL, MySQL y MongoDB
- Sistemas de alto rendimiento — Rust, C++, OpenGL, GPU compute

## Selected work

### GitTeam — gestor de tickets local-first

Cada ticket es un archivo Markdown dentro de un repositorio Git que vos controlás. No hay servidor, no hay cuenta, no hay base de datos de terceros. El equipo colabora compartiendo el repositorio, de forma asíncrona.

Rust · Tauri · React · TypeScript

[![CI](https://github.com/astivens/GitTeamII/actions/workflows/ci.yml/badge.svg)](https://github.com/astivens/GitTeamII/actions/workflows/ci.yml)
[![release](https://img.shields.io/github/v/release/astivens/GitTeamII)](https://github.com/astivens/GitTeamII/releases/latest)

[astivens/GitTeamII](https://github.com/astivens/GitTeamII)

### Simulador de Dinámica Galáctica N-Body

Simulador de física N-body con renderizado en GPU. Gravitación universal y segunda ley de Newton sobre partículas con mezcla aditiva y mapas de calor por velocidad, con la simulación completa en Compute Shaders: 10.000 a 50.000 partículas a 60 FPS. Incluye curva de energía del sistema y curva de rotación galáctica.

C++17 · OpenGL 4.3 · Compute Shaders · CMake

[astivens/Simulador-de-creaci-n-de-galaxias](https://github.com/astivens/Simulador-de-creaci-n-de-galaxias)

### Bases de datos federadas con Trino

Trino consultando PostgreSQL, MySQL y MongoDB desde un único punto de consulta. Cada motor sigue siendo el dueño de su dominio; el problema se resuelve en la capa de consulta, no duplicando datos.

Trino · PostgreSQL · MySQL · MongoDB · Docker Compose

[astivens/MiniClassBDF](https://github.com/astivens/MiniClassBDF)

### Análisis NBA — predicción con 4 Factores y Elo

Modelo de predicción que combina los 4 Factores de Oliver (60%) con un sistema Elo ajustado por margen de victoria y ventaja de casa (40%). Datos desde la API oficial de la NBA, persistencia en SQLite y despliegue en Docker.

Python · Streamlit · Plotly · SQLite

[astivens/AnalisisNBA](https://github.com/astivens/AnalisisNBA)

### Red Neuronal RBF

Red de funciones de base radial para clasificación de datasets: carga de datos, cálculo de estadísticas, entrenamiento iterativo y generación de métricas y gráficas. Pipeline reproducible en Docker.

Python · SciPy · NumPy · Docker

[astivens/RedRBF](https://github.com/astivens/RedRBF)

### Talleres de Bases de Datos Avanzadas

Cuatro talleres con Docker, cada uno con su `docker-compose` y scripts SQL: bases federadas con Trino, particionamiento, indexación sobre un millón de registros y replicación master-slave con GTID. Los errores de los enunciados originales fueron corregidos.

Trino · PostgreSQL · MySQL · SQL Server · Docker

[astivens/TLLBDA](https://github.com/astivens/TLLBDA)

### TempoSage — productividad con IA en móvil

Gestión de hábitos y calendario con recomendaciones personalizadas de bloques de tiempo. Cada cambio pasa por análisis de calidad de código y cobertura de pruebas automatizadas.

Dart · Flutter · SonarQube · CI/CD

[![build](https://github.com/astivens/TempoSageMovil/actions/workflows/build.yml/badge.svg)](https://github.com/astivens/TempoSageMovil/actions/workflows/build.yml)

[astivens/TempoSageMovil](https://github.com/astivens/TempoSageMovil)

### SmartComedor — gestión de servicio de comedor universitario

Registro de estudiantes, control de pagos, supervisión de almuerzos y administración del servicio. Frontend y backend separados, autenticación con tokens de acceso y refresco, perfiles de despliegue diferenciados para desarrollo y producción.

React · TypeScript · Node.js · Express · PostgreSQL · JWT · Docker

[astivens/SmartDinningRoom](https://github.com/astivens/SmartDinningRoom)

---

## Stack

```
Rust · C++ · TypeScript · Python · Dart · SQL · Bash

Linux · Docker · Ansible · Open vSwitch · Mininet · OpenFlow

PostgreSQL · MySQL · MongoDB · SQLite · Trino · Redis

GitHub Actions · SonarQube · CMake · OpenGL · Railway
```

## Contact

GitHub — [@astivens](https://github.com/astivens) · Correo — [anuar.sierra.dev@gmail.com](mailto:anuar.sierra.dev@gmail.com)
