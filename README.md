<picture>
  <source media="(prefers-color-scheme: dark)" srcset="readmefetch.svg">
  <source media="(prefers-color-scheme: light)" srcset="readmefetch-light.svg">
  <img alt="Terminal con los datos del perfil de Anuar Sierra: rol, foco, stack y actividad en GitHub" src="readmefetch.svg" width="100%">
</picture>

<br>

Systems engineer. Trabajo en la capa donde se conectan las piezas: redes, automatización de infraestructura y sistemas heterogéneos que hay que hacer que hablen bien entre sí.

Lo que más me interesa es el punto donde el problema deja de ser "escribir código" y pasa a ser "hacer que cinco cosas distintas funcionen juntas" — un router que se configura solo, tres motores de base de datos consultables desde uno, o una simulación con 50.000 partículas corriendo en la GPU.

---

## Focus

- Automatización de infraestructura — Ansible, GitHub Actions, Terraform
- Redes y datos programables — OpenFlow, Open vSwitch, Mininet, TCP/IP
- Integración de datos heterogéneos — Trino sobre PostgreSQL, MySQL y MongoDB
- Sistemas de alto rendimiento — Rust, C++, OpenGL, GPU compute

---

<img src="assets/cards/profile.svg" alt="Perfil de Anuar Sierra: nombre, bio, contributions, commits, pull requests, repos y lenguajes más usados" width="100%">

<table>
  <tr>
    <td width="50%"><img src="assets/cards/langs.svg" alt="Lenguajes más usados: JavaScript, Python, Rust, C++ y otros" width="100%"></td>
    <td width="50%"><img src="assets/cards/skyline.svg" alt="Skyline 3D de contribuciones por día" width="100%"></td>
  </tr>
  <tr>
    <td colspan="2"><img src="assets/cards/punchcard.svg" alt="Ritmo de trabajo: commits por hora y día de la semana" width="100%"></td>
  </tr>
</table>

---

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

---

## Stack

```
Lenguajes    Rust · C++ · TypeScript · Python · SQL · Bash

Sistemas     Linux · Docker · Ansible · Open vSwitch · Mininet · OpenFlow

Datos        PostgreSQL · MySQL · MongoDB · SQLite · Trino · Redis

Plataformas  GitHub Actions · CMake · OpenGL · Railway
```

## Contact

<p align="left">
  <a href="https://github.com/astivens"><img src="assets/badges/github.svg" alt="GitHub @astivens" height="28"></a>
  <a href="mailto:anuar.sierra.dev@gmail.com"><img src="assets/badges/email.svg" alt="Email anuar.sierra.dev@gmail.com" height="28"></a>
</p>
