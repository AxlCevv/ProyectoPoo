# TODO - Sistema de Admisión y Nivelación (Tkinter + JSON)

## Paso 1: Correcciones de consistencia (DOMINIO)
- [ ] Corregir bugs evidentes que rompen ejecución real (p.ej. `AulaVirtual.id_aula`).
- [ ] Revisar constructores/imports que no coinciden (para que `main.py` y GUI puedan instanciar correctamente).

## Paso 2: Persistencia JSON (sin BD)
- [ ] Crear `json_store.py` para cargar/guardar listas desde `data/*.json`.
- [ ] Crear `repositorios.py` con repositorios simples para: usuarios, estudiantes, matrículas, asistencias, evaluaciones.
- [ ] Definir formato JSON por tipo (lista de dicts) y mapeo a objetos.

## Paso 3: GUI Tkinter elegante
- [ ] Crear `gui_app.py` con ventana, sidebar tipo universidad y panel central.
- [ ] Implementar login por rol usando la cadena de `GestionUsuario2.py`.
- [ ] Módulos GUI: Estudiantes, Matrículas, Asistencia, Evaluaciones, Reportes.

## Paso 4: Reportes con patrones
- [ ] Conectar GUI con `factoryreportes.py` (ReporteFactory).

## Paso 5: Integración
- [ ] Actualizar `main.py` para arrancar la GUI.
- [ ] Ejecutar `python main.py` y validar persistencia JSON (guardar/cargar).

