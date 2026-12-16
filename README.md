# Hola, soy Anuar Sierra 👋

Ingeniero de sistemas. Trabajo en la capa donde se conectan las piezas: redes, automatización de infraestructura, e integración de sistemas que no se entienden entre sí.

Me atrae el punto donde el problema deja de ser "escribir código" y pasa a ser "hacer que cinco cosas distintas hablen bien entre ellas" — un router que se configura solo, tres motores de base de datos consultables desde uno, o una simulación con 50.000 partículas corriendo en la GPU.

---

## 📊 Stats

<p align="center">
  <a href="https://github.com/stats-organization/github-stats-extended">
    <img height="200" src="https://github-readme-stats-extended.vercel.app/api?username=astivens&show_icons=true&theme=default&hide_border=true&include_all_commits=true&count_private=true" alt="Anuar Sierra GitHub Stats" />
  </a>
  <a href="https://github.com/stats-organization/github-stats-extended">
    <img height="200" src="https://github-readme-stats-extended.vercel.app/api/top-langs?username=astivens&layout=compact&theme=default&hide_border=true" alt="Top Languages" />
  </a>
</p>

---

## 🔧 Stack

<p>
  <img src="https://img.shields.io/badge/Rust-20232A?logo=rust&logoColor=white&style=flat-square" alt="Rust" />
  <img src="https://img.shields.io/badge/C%2B%2B-00599C?logo=cplusplus&logoColor=white&style=flat-square" alt="C++" />
  <img src="https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white&style=flat-square" alt="TypeScript" />
  <img src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white&style=flat-square" alt="Python" />
  <img src="https://img.shields.io/badge/Dart-0175C2?logo=dart&logoColor=white&style=flat-square" alt="Dart" />
  <img src="https://img.shields.io/badge/SQL-025E8C?logo=postgresql&logoColor=white&style=flat-square" alt="SQL" />
</p>

<p>
  <img src="https://img.shields.io/badge/Linux-000000?logo=linux&logoColor=white&style=flat-square" alt="Linux" />
  <img src="https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white&style=flat-square" alt="Docker" />
  <img src="https://img.shields.io/badge/Ansible-EE0000?logo=ansible&logoColor=white&style=flat-square" alt="Ansible" />
  <img src="https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white&style=flat-square" alt="PostgreSQL" />
  <img src="https://img.shields.io/badge/MySQL-4479A1?logo=mysql&logoColor=white&style=flat-square" alt="MySQL" />
  <img src="https://img.shields.io/badge/MongoDB-47A248?logo=mongodb&logoColor=white&style=flat-square" alt="MongoDB" />
  <img src="https://img.shields.io/badge/Trino-DD00A1?logo=trino&logoColor=white&style=flat-square" alt="Trino" />
  <img src="https://img.shields.io/badge/OpenGL-000000?logo=opengl&logoColor=white&style=flat-square" alt="OpenGL" />
  <img src="https://img.shields.io/badge/GitHub%20Actions-2088FF?logo=githubactions&logoColor=white&style=flat-square" alt="GitHub Actions" />
</p>

---

## 🚀 Proyectos

### GitTeam — gestor de tickets local-first

Cada ticket es un archivo Markdown dentro de un repositorio Git que vos controlás. No hay servidor, no hay cuenta, no hay base de datos de terceros. El equipo colabora compartiendo el repositorio, de forma asíncrona. Escrito en Rust sobre Tauri, con React y TypeScript en el front.

[![CI](https://github.com/astivens/GitTeamII/actions/workflows/ci.yml/badge.svg)](https://github.com/astivens/GitTeamII/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/astivens/GitTeamII?label=release)](https://github.com/astivens/GitTeamII/releases/latest)

[`astivens/GitTeamII`](https://github.com/astivens/GitTeamII)

---

### Simulador de Dinámica Galáctica N-Body

Simulador de física N-body para galaxias con renderizado en GPU. Mecánica traslacional con gravitación universal y segunda ley de Newton, partículas con mezcla aditiva y mapas de calor por velocidad, y 100% de la simulación en Compute Shaders: 10.000 a 50.000 partículas a 60 FPS. Incluye gráfica de energía del sistema y curva de rotación galáctica.

C++17 · OpenGL 4.3 · Compute Shaders · CMake

[`astivens/Simulador-de-creaci-n-de-galaxias`](https://github.com/astivens/Simulador-de-creaci-n-de-galaxias)

---

### Bases de datos federadas con Trino

Arquitectura de datos federados: Trino consultando **PostgreSQL, MySQL y MongoDB al mismo tiempo** desde un único punto de consulta. Cada motor sigue siendo el dueño de su dominio; el problema se resuelve en la capa de consulta.

Trino · PostgreSQL · MySQL · MongoDB · Docker Compose

[`astivens/MiniClassBDF`](https://github.com/astivens/MiniClassBDF)

---

### Análisis NBA — predicción con 4 Factores y Elo

Aplicación web interactiva de análisis y comparación de equipos. El modelo de predicción combina los **4 Factores de Oliver** (60%) con un **sistema Elo** (40%) ajustado por margen de victoria y ventaja de casa específica por equipo. Datos actualizados desde la API oficial de la NBA, persistencia en SQLite y despliegue en Docker.

Python · Streamlit · Plotly · SQLite · Docker

[`astivens/AnalisisNBA`](https://github.com/astivens/AnalisisNBA)

---

### Red Neuronal RBF

Implementación de una red de funciones de base radial para clasificación de datasets: carga automática de datos, cálculo de estadísticas, entrenamiento iterativo y generación de métricas y gráficas. Pipeline completo y reproducible en Docker.

Python · Docker · SciPy · NumPy

[`astivens/RedRBF`](https://github.com/astivens/RedRBF)

---

### Talleres de Bases de Datos Avanzadas

Cuatro talleres prácticos listos para ejecutar con Docker, cada uno con su `docker-compose` y scripts SQL. Bases de datos federadas con Trino, particionamiento, indexación sobre un millón de registros y replicación master-slave con GTID. Los errores de los enunciados originales fueron corregidos.

Trino · PostgreSQL · MySQL · SQL Server · Docker

[`astivens/TLLBDA`](https://github.com/astivens/TLLBDA)

---

### TempoSage — productividad con IA en móvil

Aplicación móvil para organizar el tiempo: seguimiento de hábitos y recordatorios, recomendaciones personalizadas de bloques de tiempo productivos, calendario integrado y modo oscuro. Cada cambio pasa por análisis de calidad de código y cobertura de pruebas automatizadas.

[![Build](https://github.com/astivens/TempoSageMovil/actions/workflows/build.yml/badge.svg)](https://github.com/astivens/TempoSageMovil/actions/workflows/build.yml)
[![SonarQube](https://github.com/astivens/TempoSageMovil/actions/workflows/sonarqube.yml/badge.svg)](https://github.com/astivens/TempoSageMovil/actions/workflows/sonarqube.yml)

Dart · Flutter · SonarQube · CI/CD

[`astivens/TempoSageMovil`](https://github.com/astivens/TempoSageMovil)

---

### SmartComedor — gestión de servicio de comedor universitario

Sistema completo de gestión de comedor: registro de estudiantes, control de pagos, supervisión de almuerzos y administración del servicio. Frontend y backend separados, autenticación con tokens de acceso y refresco, y perfiles de despliegue diferenciados para desarrollo y producción.

React + TypeScript · Node.js · Express · PostgreSQL · JWT · Docker

[`astivens/SmartDinningRoom`](https://github.com/astivens/SmartDinningRoom)

---

## 🧰 Herramientas

**Sistemas y redes** — Linux, Docker, Ansible, Open vSwitch, Mininet, OpenFlow, TCP/IP, DNS, DHCP, VLSM

**Datos** — PostgreSQL, MySQL, SQL Server, MongoDB, SQLite, Trino, Redis

**Lenguajes** — Rust, C++, TypeScript, Python, Dart, SQL, Bash

**Plataformas** — GitHub Actions, SonarQube, Railway, CMake, OpenGL

---

## 📫 Contacto

- GitHub — [@astivens](https://github.com/astivens)
- Correo — [anuar.sierra.dev@gmail.com](mailto:anuar.sierra.dev@gmail.com)
