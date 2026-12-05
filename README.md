# 🚌 Panel Administrativo y App Web (PWA iOS) · Nuevo California S.A.

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.1%2B-092e20.svg)](https://www.djangoproject.com/)
[![Render](https://img.shields.io/badge/Render-Deployed%20Live-brightgreen.svg)](https://gestion-transporte-california.onrender.com)
[![Spring Boot](https://img.shields.io/badge/Spring%20Boot-4.0%20(Java%2021)-6DB33F.svg)](https://spring.io/)
[![Android](https://img.shields.io/badge/Android-Kotlin%20%7C%20Jetpack%20Compose-3DDC84.svg)](https://developer.android.com/)

> **Plataforma Integral de Transporte Urbano** para la gestión operativa en tiempo real, control de flota y conductores, despacho de vueltas, monitoreo satelital GPS, seguridad ciudadana (*Viaje Seguro*) y App Web instalable (PWA iOS/Android) en Trujillo, Perú.

---

## 🔗 Ecosistema Completo y URLs en Producción

| Componente | Repositorio GitHub | URL en Producción |
|---|---|---|
| **Panel Administrativo + PWA iOS (este repo)** | [XsosaM/transporte-california-web](https://github.com/XsosaM/transporte-california-web) | https://gestion-transporte-california.onrender.com/ |
| **App Web Pasajero (PWA iOS/Android)** | [XsosaM/transporte-california-web](https://github.com/XsosaM/transporte-california-web) | https://gestion-transporte-california.onrender.com/truxigo/ |
| **API REST + Telemetría (Spring Boot)** | [XsosaM/transporte-california-api](https://github.com/XsosaM/transporte-california-api) | https://transporte-california-api.onrender.com/api/v1/ |
| **App Móvil Android (Kotlin + Compose)** | [XsosaM/truxigo-android](https://github.com/XsosaM/truxigo-android) | APKs `TruxiGo_Pasajero.apk` y `TruxiGo_Conductor.apk` |

---

## 🏛️ Diagrama de Arquitectura del Sistema

```mermaid
flowchart TB
    subgraph Clientes ["📱 Clientes Móviles y Web"]
        AppPasajero["TruxiGo Pasajero\n(Android · Kotlin + Compose)"]
        AppConductor["TruxiGo Conductor\n(Android · Foreground GPS + Room)"]
        PwaIos["TruxiGo Web / iOS PWA\n(/truxigo/ · Safari / Chrome)"]
        PanelWeb["Panel Administrativo Web\n(Django 5 + Gunicorn + WhiteNoise)"]
    end

    subgraph CloudBackend ["☁️ Backend en Render Cloud (Docker)"]
        ApiRest["API REST Spring Boot 4 (Java 21)\nJWT + API Key + PostGIS"]
        Telemetria["Módulo de Telemetría Inteligente\n(/api/telemetria/resumen · Circuit Breaker)"]
        ApiRest <--> Telemetria
    end

    subgraph DatosYServicios ["🗄️ Base de Datos y Servicios Externos"]
        NeonDB[("Neon PostgreSQL 16\n+ PostGIS 3.6.4 (EPSG:4326)")]
        Firebase["Firebase\n(Google Sign-In + FCM Push)"]
    end

    AppPasajero -->|"HTTPS REST + X-API-Key"| ApiRest
    AppConductor -->|"HTTPS REST + JWT Bearer"| ApiRest
    PwaIos -->|"HTTPS"| PanelWeb
    PanelWeb <-->|"Sincronización Bidireccional\n(X-API-Key Django)"| ApiRest
    ApiRest -->|"JDBC / JPA"| NeonDB
    AppPasajero -.-> Firebase
```

---

## 🗂️ Modelo Entidad-Relación (MER — Base Central PostgreSQL + PostGIS)

```mermaid
erDiagram
    EMPRESAS ||--o{ LINEAS : opera
    EMPRESAS ||--o{ UNIDADES : posee
    EMPRESAS ||--o{ PERSONAL : emplea
    LINEAS ||--o{ RUTAS : tiene
    LINEAS ||--o{ UNIDADES : asignada_a
    RUTAS ||--o{ RUTA_PARADEROS : contiene
    PARADEROS ||--o{ RUTA_PARADEROS : pertenece_a
    RUTAS ||--o{ PROGRAMACION_TURNOS : programa
    UNIDADES ||--o{ PROGRAMACION_TURNOS : asignada_en
    PERSONAL ||--o{ PROGRAMACION_TURNOS : conduce
    PERSONAL ||--o| USUARIOS_CONDUCTORES : credencial_app
    RUTAS ||--o{ ALERTAS_RUTA : genera
    PROGRAMACION_TURNOS ||--o{ POSICIONES_GPS : registra

    EMPRESAS {
        int id PK
        varchar ruc UK
        varchar razon_social
        varchar estado
    }
    LINEAS {
        int id PK
        int empresa_id FK
        varchar letra_identificador
        varchar color_ruta
    }
    RUTAS {
        int id PK
        int linea_id FK
        varchar sentido
        numeric tarifa_regular
        geometry geom_trazado
        boolean activa
    }
    PARADEROS {
        int id PK
        varchar nombre
        varchar referencia
        geometry geom_ubicacion
    }
    RUTA_PARADEROS {
        int ruta_id FK
        int paradero_id FK
        int orden
    }
    UNIDADES {
        int id PK
        int empresa_id FK
        int linea_id FK
        varchar numero_padron
        varchar placa UK
        int capacidad_pasajeros
        date fecha_soat_vencimiento
        date fecha_revision_tecnica_vencimiento
        varchar estado
    }
    PERSONAL {
        int id PK
        int empresa_id FK
        varchar dni UK
        varchar nombres
        varchar apellidos
        varchar rol
        varchar numero_licencia
        date licencia_vencimiento
        varchar estado
    }
    USUARIOS_CONDUCTORES {
        int id PK
        int personal_id FK
        varchar username UK
        varchar password_hash
        boolean activo
    }
    PROGRAMACION_TURNOS {
        int id PK
        int ruta_id FK
        int unidad_id FK
        int personal_id FK
        date fecha
        time hora_salida_programada
        time hora_llegada_estimada
        time hora_salida_real
        time hora_llegada_real
        varchar estado
    }
    ALERTAS_RUTA {
        int id PK
        int incidencia_django_id
        int ruta_id FK
        varchar categoria
        varchar severidad
        varchar titulo
        text descripcion
        varchar ubicacion
        boolean activa
    }
    POSICIONES_GPS {
        bigint id PK
        int turno_id FK
        double latitud
        double longitud
        float velocidad_kmh
        timestamp registrado_en
    }
    USUARIOS_PASAJEROS {
        int id PK
        varchar email UK
        varchar nombre
        varchar password_hash
        boolean activo
    }
    USUARIOS_ADMIN {
        int id PK
        varchar username UK
        varchar password_hash
        varchar rol
        boolean activo
    }
```

---

## 📅 Diagrama GANTT del Proyecto (Metodología Ágil Scrum — 4 Sprints)

```mermaid
gantt
    title Cronograma de Ejecución Ágil — Sistema de Transporte Nuevo California S.A. (2026)
    dateFormat  YYYY-MM-DD
    axisFormat  %d/%m

    section Sprint 1 · Inception y Viabilidad
    Definición del proyecto y Agile Inception Deck       :done, s1a, 2026-08-28, 7d
    Product Backlog inicial (20 HU / 4 Épicas)           :done, s1b, 2026-09-04, 10d

    section Sprint 2 · Levantamiento y UX/UI
    Levantamiento administrativo Nuevo California        :done, s2a, 2026-09-16, 8d
    Wireframes Panel Web y App Móvil (DoR)               :done, s2b, 2026-09-24, 9d

    section Sprint 3 · BD Central, API e Interfaces
    MER y Base Central PostgreSQL + PostGIS              :done, s3a, 2026-10-05, 8d
    Interfaces Panel Web y App Android Compose           :done, s3b, 2026-10-05, 10d
    API REST Spring Boot (Endpoints iniciales)           :done, s3c, 2026-10-12, 11d
    Sprint Review y Retrospectiva Sprint 3               :milestone, m3, 2026-10-25, 0d

    section Sprint 4 · Integración E2E y Producción
    Seguridad JWT, API Key y Login Corporativo           :done, s4a, 2026-11-02, 5d
    Integración E2E (BD + API + Django + Android)        :done, s4b, 2026-11-07, 7d
    Despliegue en Render Cloud y Neon PostgreSQL         :done, s4c, 2026-11-14, 5d
    Pruebas UAT, Auditoría QA y Cierre Final             :done, s4d, 2026-11-19, 1d
```

---

## 🚀 Módulos Principales de la Plataforma Web
1. **Centro de Control & Monitoreo en Vivo:** mapa interactivo con capas de Google Maps y Satélite, buses en vivo, ocupación y pasajeros en espera.
2. **Gestión de Flota, Conductores y Credenciales App:** control de SOAT, revisión técnica, brevete y asignación de correo/usuario y contraseña corporativa para `TruxiGo Conductor` con cancelación en cascada si una unidad o conductor pasa a inactivo.
3. **Despacho, Turnos e Incidencias:** registro de salidas, llegadas, pasos por paraderos de control e incidencias operativas con alertas sonoras.
4. **Estado del Servicio:** monitoreo en lenguaje claro de la operación del sistema.
5. **Viaje Seguro & PWA iOS (`/truxigo/`):** seguimiento público en vivo por enlace compartible y app web instalable para iPhone/Android.

---

## 💻 Guía de Despliegue (Local y Servidor en Producción)

### A. Ejecución Local
```bash
git clone https://github.com/XsosaM/transporte-california-web.git
cd transporte-california-web

python -m venv .venv
# Windows: .\.venv\Scripts\Activate.ps1  |  Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py test gestion
python manage.py runserver 0.0.0.0:8000
```

### B. Despliegue en Servidor de Producción (Render Cloud / VPS Linux)
1. **Variables de entorno:**
   - `DJANGO_SECRET_KEY`: clave secreta de Django.
   - `DJANGO_DEBUG`: `False`.
   - `TRANSPORTE_API_BASE_URL`: `https://transporte-california-api.onrender.com/api/v1`
   - `TRANSPORTE_DJANGO_API_KEY`: clave de integración Django ↔ Spring Boot.
   - `TRANSPORTE_APP_API_KEY`: clave pública de lectura de la API.
2. **Comando de compilación (*Build Command*):**
   ```bash
   pip install -r requirements.txt && python manage.py migrate --noinput && python manage.py collectstatic --noinput
   ```
3. **Comando de arranque (*Start Command*):**
   ```bash
   gunicorn appweb.wsgi:application --bind 0.0.0.0:$PORT
   ```
4. **Verificación:** acceder a `/acceso/` e iniciar sesión con las credenciales administrativas.

---

## 📜 Historial de Cambios
Ver **[CHANGELOG.md](CHANGELOG.md)**.

## 👥 Equipo de Desarrollo
- **Xander Sosa** ([@XsosaM](https://github.com/XsosaM)) — Scrum Master, Arquitectura, Cloud Deployment, UI Responsive e Integración Android.
- **Royer Muñoz** ([@REMXX-02](https://github.com/REMXX-02)) — Modelado de datos inicial y estructura base de gestión.
