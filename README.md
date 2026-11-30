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

## Enlaces a evidencias

| Evidencia | Enlace / ruta |
|---|---|
| Código fuente final | `total.py` en commit `6fe1804` (tag `v0.2`) |
| Pruebas unitarias | `test_total.py` en commit `6fe1804` |
| Workflow de integración continua | `.github/workflows/calidad.yml` |
| Tag línea base (con defecto) | `v0.1` → commit `4963933` |
| Tag versión corregida | `v0.2` → commit `6fe1804` |
| Run de Actions v0.1 (rojo, línea base) | URL en `evidencias/ejecucion_v0.1_actions.txt` |
| Run de Actions v0.2 (verde, verificación) | <https://github.com/gbordae/calidad-lab10/actions/runs/46446500743> |
| Log local de la línea base | `evidencias/ejecucion_v0.1.txt` |
| Log local de la verificación | `evidencias/ejecucion_v0.2.txt` |
| Plantillas P1–P6 | Secciones **P1** a **P6** de este README |

## Decisión de liberación

**Autorizada.** La versión final **v0.2** (commit `6fe1804`, tag `v0.2`) cumple las cuatro metas de la regla de liberación:

| Indicador | Valor final | Meta | Estado |
|---|---|---|---|
| Pruebas aprobadas | 4/4 = 100 % | 100 % | ✅ |
| Trazabilidad validada | 3/3 = 100 % | 100 % | ✅ |
| Defectos altos abiertos | 0 | 0 | ✅ |
| Hallazgos de Ruff | 0 | 0 | ✅ |

Todas las evidencias corresponden a la **misma versión evaluada** (`v0.2` · `6fe1804`). El detalle se encuentra en **P5 · Tablero de control** y el acta en **P6 · Acta de revisión y mejora**.

## Cuestionario

Las tres respuestas razonadas se desarrollan en el **informe adjunto, sección VII**. Síntesis:
1. Proceso definido evidenciado por P1 + cadena v0.1→v0.2→P4/P5; adopción organizacional pendiente (declarada en P6).
2. Verificación = técnica (pruebas + Ruff); validación = RQ-02 exige ambas pruebas sobre la misma versión evaluada.
3. Liberación pendiente: sin evidencia de análisis estático en versión final no se cumplen las cuatro metas simultáneas.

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
| T1 | Definir el proceso (P1) | ✅ Hecho | Estudiante | Ficha versionada completa | P1 v1.0 |
| T2 | Crear repositorio y archivos base | ✅ Hecho | Estudiante | 3 archivos creados + commit `v0.1` | commit `4963933` · tag `v0.1` |
| T3 | Ejecutar línea base | ✅ Hecho | Estudiante | Salida con 3/4 pruebas y Ruff registrado | `evidencias/ejecucion_v0.1.txt` + run de Actions (URL en `ejecucion_v0.1_actions.txt`) |
| T4 | Registrar INC-01 e INC-02 | ✅ Hecho | Estudiante | P3 completo con severidad justificada | P3 (INC-01, INC-02) |
| T5 | Corregir defectos y versionar | ✅ Hecho | Estudiante | 4/4 pruebas + commit `v0.2` | commit `6fe1804` · tag `v0.2` |
| T6 | Medir y trazar | ✅ Hecho | Estudiante | P4 y P5 completos con datos observados | P4, P5 |
| T7 | Revisar y liberar | ✅ Hecho | Estudiante | Acta P6 + decisión de liberación | P6 |

---

# P3 · Incidencias

## INC-01 · Defecto en el límite de aplicación del descuento

| Campo | Valor |
|---|---|
| **Requisito y prueba** | RQ-02 · `test_umbral` |
| **Versión inicial** | v0.1 · commit `4963933` |
| **Pasos de reproducción** | Ejecutar `total(100)` desde el intérprete de Python o vía `test_umbral`. |
| **Esperado** | 90 |
| **Observado** | 100 |
| **Severidad** | **Alta** — incumple una regla de negocio (descuento no aplicado en el umbral exacto). |
| **Cambio correctivo** | En `total.py`: `if monto > 100:` → `if monto >= 100:`. |
| **Repetición** | Segunda ejecución sobre v0.2: `test_umbral` **OK**. |
| **Estado** | Abierta → Corregida → Cerrada (con evidencia en Fase 5). |

## INC-02 · Bloque de imports sin separar (Ruff I001)

| Campo | Valor |
|---|---|
| **Requisito y prueba** | RQ-01, RQ-02, RQ-03 · transversal a `test_total.py` (no rompe ninguna prueba funcional). |
| **Versión inicial** | v0.1 · commit `4963933` |
| **Pasos de reproducción** | Ejecutar `python -m ruff check .`. |
| **Esperado** | 0 hallazgos |
| **Observado** | `I001 Import block is un-sorted or un-formatted` en `test_total.py:1:1` |
| **Severidad** | **Baja** — no afecta comportamiento; afecta la calidad estática y bloquea la regla de liberación. |
| **Cambio correctivo** | Insertar línea en blanco entre `import unittest` y `from total import total`. |
| **Repetición** | Segunda ejecución sobre v0.2: `All checks passed!` |
| **Estado** | Abierta → Corregida → Cerrada (con evidencia en Fase 5). |

---

# P4 · Matriz de trazabilidad

Versión evaluada: **v0.2** · commit `6fe1804` · tag `v0.2`  
Ejecución de referencia: `evidencias/ejecucion_v0.2.txt` + run de GitHub Actions (ver P5).

| Requisito | Criterio | Prueba(s) | Versión | Ejecución | Resultado | Incidencia asociada |
|---|---|---|---|---|---|---|
| RQ-01 · Sin descuento | 99 → 99 | `test_menor` | v0.2 | `ejecucion_v0.2.txt` | ✅ OK | — |
| RQ-02 · Con descuento | 100 → 90 y 101 → 91 | `test_umbral`, `test_mayor` | v0.2 | `ejecucion_v0.2.txt` | ✅ OK | INC-01 (cerrada) |
| RQ-03 · Rechazo de monto negativo | -1 → `ValueError` | `test_negativo` | v0.2 | `ejecucion_v0.2.txt` | ✅ OK | — |

**Requisitos validados en v0.2: 3/3 = 100 %**, todos con evidencia enlazada a la misma versión evaluada.

**Contraste con v0.1 (línea base):** 2/3 = 66.7 % — RQ-02 no quedaba validado porque `test_umbral` fallaba (INC-01). INC-02 no afectaba la validación funcional (era hallazgo estático), pero bloqueaba la regla de liberación por el indicador "análisis estático".

---

# P5 · Tablero de control

Versión evaluada: **v0.2** · commit `6fe1804` · tag `v0.2`.

| Indicador | Línea base (v0.1) | Valor final (v0.2) | Meta | Evidencia | Decisión |
|---|---|---|---|---|---|
| **Pruebas aprobadas** | 3/4 = 75 % | 4/4 = 100 % | 100 % | `evidencias/ejecucion_v0.2.txt` · run Actions v0.2 | ✅ Cumple |
| **Trazabilidad validada** | 2/3 = 66.7 % | 3/3 = 100 % | 100 % | P4 (esta matriz) | ✅ Cumple |
| **Defectos altos abiertos** | 1 (INC-01) | 0 | 0 | INC-01 cerrada en P3 + evidencia de v0.2 | ✅ Cumple |
| **Análisis estático (Ruff)** | 1 hallazgo (I001 · INC-02) | 0 hallazgos | 0 | `evidencias/ejecucion_v0.2.txt` · run Actions v0.2 | ✅ Cumple |

**Enlaces de ejecución:**
- Run **v0.1** (rojo, línea base): URL registrada en `evidencias/ejecucion_v0.1_actions.txt`.
- Run **v0.2** (verde, verificación): <https://github.com/gbordae/calidad-lab10/actions/runs/46446500743>

**Regla de liberación aplicada:** las **cuatro metas** se cumplen y todas las evidencias corresponden a la **misma versión final** (`v0.2` · `6fe1804`). → **Liberación autorizada.**

---

# P6 · Acta de revisión y mejora

Versión revisada: **v0.2** · commit `6fe1804` · tag `v0.2`  
Revisión realizada por: Estudiante (rol único del piloto, autorrevisión didáctica).  
Fecha de revisión: 2026-11-30.

| Criterio | Estado | Evidencia | Hallazgo | Acción | Responsable | Plazo |
|---|---|---|---|---|---|---|
| **Proceso definido** | ✅ Cumple | P1 v1.0 (alcance, responsables, criterios, adaptación) | Ninguno | — | Estudiante | — |
| **Aplicación demostrada** | ✅ Cumple | v0.1 (`4963933`) → INC-01/INC-02 → v0.2 (`6fe1804`) + repetición en Fase 5 | Ninguno | — | Estudiante | — |
| **Evidencia coherente** | ✅ Cumple | P4 (3/3) y P5 (4 metas) sobre el mismo commit `6fe1804`; logs de v0.2 enlazados | Ninguno | — | Estudiante | — |
| **Preparación organizacional** | ⚠️ Parcial | No hay evidencia de uso en otros proyectos, formación ni revisión independiente | Falta adopción sostenida a nivel organizacional | Programar una segunda iteración del piloto en otro proyecto del curso; documentar formación y revisión independiente | Estudiante / Docente | Próxima iteración (semestre 2026-II) |
| **Mejora del proceso (lección aprendida)** | ✅ Cumple | El piloto deja la lección: "el primer pipeline rara vez sale limpio; conviene registrar hallazgos estáticos como incidencia separada" | Sugerencia: incorporar `pre-commit` con Ruff y añadir pruebas de borde (monto = 0, monto no entero) | Incorporar `pre-commit` y dos pruebas de borde al proceso estándar para el siguiente ciclo | Estudiante | Próximo ciclo (iteración 2) |

## Decisión de liberación

**Autorizada.** Se cumplen las cuatro metas de la regla de liberación (pruebas 100 %, trazabilidad 100 %, defectos altos abiertos 0, análisis estático 0) y todas las evidencias corresponden a la misma versión final (`v0.2` · `6fe1804`).

## Pendientes de preparación organizacional

- Uso sostenido en más de un proyecto (segunda iteración del piloto).
- Formación formal del equipo en el proceso estándar.
- Revisión independiente por un par o evaluador autorizado.
- Cierre de la brecha de preparación organizacional **antes** de una evaluación CMMI formal.
