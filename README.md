# Lab 10 — Implementación de un Modelo de Calidad de Software

**Curso:** Calidad de Software — Semestre 8  
**Docente:** M. en C. Jesús Martín Silva Fernández  
**Estudiante:** Gabriela Nayely Borda Espinoza  
**Universidad:** Universidad Nacional de San Agustín — Facultad de Ingeniería de Producción y Servicios — Escuela Profesional de Ingeniería de Sistemas  

---

## Descripción del piloto

Piloto ágil de calidad de software inspirado en CMMI nivel 3, aplicado a la función `total()`, que otorga un descuento de S/ 10 en compras de S/ 100 o más y rechaza montos negativos.

## Estructura del repositorio

| Ruta | Descripción |
|---|---|
| `total.py` | Lógica de la regla de negocio |
| `test_total.py` | Pruebas unitarias (4 casos) |
| `.github/workflows/calidad.yml` | Integración continua: Ruff + unittest |
| `evidencias/` | Registros locales de ejecución |
| `README.md` | Este documento: P1, P2 y decisión de liberación |

## Decisión de liberación

*(Se completará al cierre del piloto.)*

## Cuestionario

*(Se completará al cierre del piloto.)*

---

# P1 · Ficha de proceso

| Campo | Contenido |
|---|---|
| **Versión** | v1.0 |
| **Objetivo y alcance** | Implementar y validar un proceso ágil de calidad para la función `total()`, que aplica un descuento de S/ 10 a compras de S/ 100 o más, dentro de un piloto que abarca desde el diagnóstico inicial hasta la decisión de liberación. |
| **Brechas iniciales** | **B1:** proceso no documentado. **B2:** verificación no reproducible (sin pruebas automatizadas, sin control de versiones, sin análisis estático). |
| **Entradas** | Requisitos RQ-01, RQ-02, RQ-03. Archivos base: `total.py` (v0.1 con defecto intencional), `test_total.py`, `.github/workflows/calidad.yml`. |
| **Secuencia de actividades** | 1. Diagnosticar brechas y definir proceso. 2. Registrar requisitos y tarjetas Kanban. 3. Crear repositorio y línea base (commit v0.1). 4. Ejecutar controles (Ruff + unittest) y registrar fallo. 5. Registrar INC-01 y aplicar corrección (commit v0.2). 6. Re-ejecutar controles y verificar 4/4. 7. Calcular indicadores y matriz de trazabilidad. 8. Revisar preparación y decidir liberación. |
| **Responsable por actividad** | Estudiante (rol único del piloto). |
| **Salidas** | Repositorio versionado (v0.1 y v0.2). Plantillas P1–P6 completas. Registros de ejecución v0.1 y v0.2 (enlaces de GitHub Actions + logs locales). `README.md` con decisión de liberación. |
| **Criterios de aceptación** | Pruebas aprobadas: 4/4 = 100 %. Trazabilidad validada: 3/3 = 100 %. Defectos altos abiertos: 0. Hallazgos de Ruff: 0. Evidencias correspondientes a la misma versión final. |
| **Adaptación y justificación** | **Kanban en tabla dentro de `README.md`** en lugar de GitHub Projects: portable, sin configuración adicional y suficiente para el alcance del piloto. **`unittest` en lugar de Selenium:** el caso se evalúa en la capa de lógica, sin interfaz web. **Ruff en lugar de Kiuwan:** no se cuenta con acceso institucional a Kiuwan. **GitHub Actions como ruta principal y ejecución local como respaldo:** garantiza reproducibilidad si Actions no está disponible, tal como prevé la guía. Todas las adaptaciones conservan los controles esenciales (verificación, trazabilidad y registro de evidencias) exigidos por CMMI nivel 3. |


---

# P2 · Tablero Kanban

Estados permitidos: **Pendiente · En curso · En verificación · Hecho**.

| ID | Tarea | Estado | Responsable | Criterio de cierre | Evidencia |
|---|---|---|---|---|---|
| T1 | Definir el proceso (P1) | Hecho | Estudiante | Ficha versionada completa | P1 v1.0 |
| T2 | Crear repositorio y archivos base | Pendiente | Estudiante | 3 archivos creados + commit `v0.1` | *(se completará en Fase 2)* |
| T3 | Ejecutar línea base | Pendiente | Estudiante | Salida con 3/4 pruebas y Ruff registrado | `evidencias/ejecucion_v0.1.txt` |
| T4 | Registrar INC-01 | Pendiente | Estudiante | P3 completo con severidad justificada | INC-01 |
| T5 | Corregir defecto y versionar | Pendiente | Estudiante | 4/4 pruebas + commit `v0.2` | `evidencias/ejecucion_v0.2.txt` |
| T6 | Medir y trazar | Pendiente | Estudiante | P4 y P5 completos con datos observados | P4, P5 |
| T7 | Revisar y liberar | Pendiente | Estudiante | Acta P6 + decisión en `README.md` | P6 |