import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date

from GestionUsuario2 import GestionUsuario
from usuarios.Admin import Administrador
from usuarios.Decano import Decano
from usuarios.Docente import Docente
from usuarios.Estudiante import Estudiante

from Curso import CursoNivelacion
from Periodoacademico import PeriodoAcademico
from Carrera import Carrera
from Matricula import Matricula
from Asistencia import Asistencia
from Detalleasistencia import DetalleAsistencia
from Evaluacion import Evaluacion

from reportes.GestionReportes import Reporte as ReporteContrato
from factoryreportes import ReporteFactory

from repositorios import (
    RepoUsuarios,
    RepoEstudiantes,
    RepoMatriculas,
    RepoAsistencias,
    RepoEvaluaciones,
)
from json_store import JsonStore


class AppSistemaNivelacion:
    def __init__(self, ventana: tk.Tk):
        self.ventana = ventana
        self.ventana.title("Sistema Universitario de Admisión y Nivelación")
        self.ventana.geometry("1100x650")
        self.ventana.minsize(1000, 600)

        self.store = JsonStore(base_dir="data")
        self.repo_usuarios = RepoUsuarios(self.store)
        self.repo_estudiantes = RepoEstudiantes(self.store)
        self.repo_matriculas = RepoMatriculas(self.store)
        self.repo_asistencias = RepoAsistencias(self.store)
        self.repo_evaluaciones = RepoEvaluaciones(self.store)

        self.gestion_usuario = GestionUsuario()
        self._cargar_usuarios_semilla_si_no_existen()
        self._cargar_usuarios_en_cadena()

        self.usuario_activo = None
        self._curso_demo = self._crear_curso_demo()

        self._construir_interfaz()

    # ── Datos iniciales ─────────────────────────────────────────────
    def _crear_curso_demo(self) -> CursoNivelacion:
        carrera = Carrera(nombre="Tecnologías de la Información", facultad="Ingeniería")
        periodo = PeriodoAcademico(nombre="2026-1", fecha_inicio="2026-05-01", fecha_fin="2026-09-30")
        return CursoNivelacion(nombre="Nivelación TI - Paralelo A", periodo=periodo, carrera=carrera)

    def _cargar_usuarios_semilla_si_no_existen(self) -> None:
        # Seed para que la GUI sea ejecutable desde el primer arranque.
        if not self.repo_usuarios.listar():
            usuarios = [
                {
                    "username": "admin",
                    "contrasena": "admin123",
                    "id_usuario": "A001",
                    "cedula": "0100000001",
                    "nombres": "Carlos",
                    "apellidos": "Mendoza",
                    "correo": "carlos@uleam.edu.ec",
                    "telefono": "",
                    "estado": "Activo",
                    "rol": "Administrador",
                    "activo": True,
                },
                {
                    "username": "decano",
                    "contrasena": "decano123",
                    "id_usuario": "D001",
                    "cedula": "0100000002",
                    "nombres": "Dra. María",
                    "apellidos": "Vélez",
                    "correo": "maria@uleam.edu.ec",
                    "telefono": "",
                    "estado": "Activo",
                    "rol": "Decano",
                    "activo": True,
                    "facultad": "Ingeniería",
                    "anios_cargo": 5,
                    "titulo": "PhD.",
                },
                {
                    "username": "docente",
                    "contrasena": "docente123",
                    "id_usuario": "DOC01",
                    "cedula": "0100000003",
                    "nombres": "Ing. Jhon",
                    "apellidos": "Doe",
                    "correo": "jhon@uleam.edu.ec",
                    "telefono": "",
                    "estado": "Activo",
                    "rol": "Docente",
                    "activo": True,
                    "titulo": "MSc.",
                    "especialidad": "Programación",
                },
                {
                    "username": "estudiante",
                    "contrasena": "est123",
                    "id_usuario": "EST01",
                    "cedula": "0100000004",
                    "nombres": "Luis",
                    "apellidos": "Piguave",
                    "correo": "luis@uleam.edu.ec",
                    "telefono": "",
                    "estado": "Activo",
                    "rol": "Estudiante",
                    "activo": True,
                    "edad": 19,
                    "discapacidad": False,
                },
            ]
            for u in usuarios:
                self.repo_usuarios.agregar(u)

    def _cargar_usuarios_en_cadena(self) -> None:
        # Construye objetos Usuario desde JSON, y los registra en GestionUsuario2.
        for u in self.repo_usuarios.listar():
            username = u.get("username", "")
            if not username:
                continue

            rol = u.get("rol", "")
            contrasena = u.get("contrasena", "")
            id_usuario = u.get("id_usuario", "")

            # Mínimo mapeo por rol.
            if rol == "Administrador":
                obj = Administrador(
                    id_usuario=id_usuario,
                    cedula=u.get("cedula", ""),
                    nombres=u.get("nombres", ""),
                    apellidos=u.get("apellidos", ""),
                    correo=u.get("correo", ""),
                    telefono=u.get("telefono", ""),
                    estado=u.get("estado", "Activo"),
                    contraseña=contrasena,
                    cargo=u.get("cargo", "Administrador"),
                )
            elif rol == "Decano":
                obj = Decano(
                    id_usuario=id_usuario,
                    cedula=u.get("cedula", ""),
                    nombres=u.get("nombres", ""),
                    apellidos=u.get("apellidos", ""),
                    correo=u.get("correo", ""),
                    telefono=u.get("telefono", ""),
                    estado=u.get("estado", "Activo"),
                    contraseña=contrasena,
                    facultad=u.get("facultad", ""),
                    anios_cargo=u.get("anios_cargo", 0),
                    titulo=u.get("titulo", ""),
                )
            elif rol == "Docente":
                obj = Docente(
                    id_usuario=id_usuario,
                    cedula=u.get("cedula", ""),
                    nombres=u.get("nombres", ""),
                    apellidos=u.get("apellidos", ""),
                    correo=u.get("correo", ""),
                    telefono=u.get("telefono", ""),
                    estado=u.get("estado", "Activo"),
                    contraseña=contrasena,
                    titulo=u.get("titulo", ""),
                    especialidad=u.get("especialidad", ""),
                )
            else:
                obj = Estudiante(
                    id_usuario=id_usuario,
                    cedula=u.get("cedula", ""),
                    nombres=u.get("nombres", ""),
                    apellidos=u.get("apellidos", ""),
                    correo=u.get("correo", ""),
                    telefono=u.get("telefono", ""),
                    estado=u.get("estado", "Activo"),
                    contraseña=contrasena,
                    edad=u.get("edad", 0),
                    discapacidad=u.get("discapacidad", False),
                )

            # Compatibilidad: GestionUsuario2 maneja username y verificar_contrasena.
            # Como el modelo base usa otros nombres, dejamos el atributo esperado en el objeto.
            obj.username = username  # tipo: ignore[attr-defined]
            obj.activo = bool(u.get("activo", True))  # tipo: ignore[attr-defined]

            self.gestion_usuario.registrar_usuario(obj)

    # ── Interfaz ─────────────────────────────────────────────────────
    def _construir_interfaz(self) -> None:
        self.controles_principales = tk.Frame(self.ventana, bg="#f4f6f8")
        self.controles_principales.pack(fill="both", expand=True)

        sidebar = tk.Frame(self.controles_principales, bg="#0b1f3a", width=240)
        sidebar.pack(side="left", fill="y")

        self.panel_central = tk.Frame(self.controles_principales, bg="#f4f6f8")
        self.panel_central.pack(side="left", fill="both", expand=True, padx=18, pady=18)

        # Título
        tk.Label(
            sidebar,
            text="U - Nivelación",
            fg="white",
            bg="#0b1f3a",
            font=("Segoe UI", 16, "bold"),
        ).pack(pady=(18, 4))
        tk.Label(
            sidebar,
            text="Sistema de Admisión",
            fg="#cfe3ff",
            bg="#0b1f3a",
            font=("Segoe UI", 10),
        ).pack(pady=(0, 18))

        botones = [
            ("Iniciar sesión", self.mostrar_login),
            ("Estudiantes", self.mostrar_seccion_estudiantes),
            ("Matrículas", self.mostrar_seccion_matriculas),
            ("Asistencia", self.mostrar_seccion_asistencia),
            ("Evaluaciones", self.mostrar_seccion_evaluaciones),
            ("Reportes", self.mostrar_seccion_reportes),
            ("Cerrar sesión", self.cerrar_sesion),
        ]

        for texto, accion in botones:
            b = tk.Button(
                sidebar,
                text=texto,
                command=accion,
                bg="#123a66",
                fg="white",
                relief="flat",
                activebackground="#1b4f86",
                activeforeground="white",
                font=("Segoe UI", 11),
            )
            b.pack(fill="x", padx=18, pady=6)

        self._render_contenido_vacio("Iniciar sesión")

    def _render_contenido_vacio(self, encabezado: str) -> None:
        for w in self.panel_central.winfo_children():
            w.destroy()

        tk.Label(
            self.panel_central,
            text=encabezado,
            font=("Segoe UI", 18, "bold"),
            bg="#f4f6f8",
            fg="#0b1f3a",
        ).pack(anchor="w")

        tk.Label(
            self.panel_central,
            text="Inicie sesión para acceder a la funcionalidad.",
            bg="#f4f6f8",
            fg="#445",
            font=("Segoe UI", 11),
        ).pack(anchor="w", pady=(12, 0))

    # ── Login ───────────────────────────────────────────────────────
    def _render_registro_cuenta(self) -> None:
        for w in self.panel_central.winfo_children():
            w.destroy()

        tk.Label(
            self.panel_central,
            text="Crear cuenta",
            font=("Segoe UI", 18, "bold"),
            bg="#f4f6f8",
            fg="#0b1f3a",
        ).pack(anchor="w")

        tk.Label(
            self.panel_central,
            text="Seleccione rol y complete los datos mínimos.",
            bg="#f4f6f8",
            fg="#445",
            font=("Segoe UI", 11),
        ).pack(anchor="w", pady=(10, 0))

        cont = tk.Frame(self.panel_central, bg="#f4f6f8")
        cont.pack(fill="both", expand=True, pady=10)

        izquierda = tk.Frame(cont, bg="#f4f6f8")
        izquierda.pack(side="left", fill="y", padx=(0, 16))

        form = tk.LabelFrame(izquierda, text="Registro", bg="#f4f6f8", padx=10, pady=10)
        form.pack(anchor="w")

        rol_var = tk.StringVar(value="Estudiante")
        tk.Label(form, text="Rol:", bg="#f4f6f8").grid(row=0, column=0, sticky="w", padx=4, pady=4)
        ttk.Combobox(form, textvariable=rol_var, values=["Administrador", "Decano", "Docente", "Estudiante"], width=22, state="readonly").grid(row=0, column=1, padx=4, pady=4)

        id_usuario_var = tk.StringVar()
        cedula_var = tk.StringVar()
        nombres_var = tk.StringVar()
        apellidos_var = tk.StringVar()
        username_var = tk.StringVar()
        contrasena_var = tk.StringVar()

        edad_var = tk.IntVar(value=19)
        discapacidad_var = tk.BooleanVar(value=False)

        def grid_row(r, label, widget):
            tk.Label(form, text=label, bg="#f4f6f8").grid(row=r, column=0, sticky="w", padx=4, pady=4)
            widget.grid(row=r, column=1, padx=4, pady=4)

        grid_row(1, "ID:", tk.Entry(form, textvariable=id_usuario_var, width=22))
        grid_row(2, "Cédula:", tk.Entry(form, textvariable=cedula_var, width=22))
        grid_row(3, "Nombres:", tk.Entry(form, textvariable=nombres_var, width=22))
        grid_row(4, "Apellidos:", tk.Entry(form, textvariable=apellidos_var, width=22))
        grid_row(5, "Username:", tk.Entry(form, textvariable=username_var, width=22))
        grid_row(6, "Contraseña:", tk.Entry(form, textvariable=contrasena_var, show="*", width=22))

        tk.Checkbutton(form, text="Discapacidad", variable=discapacidad_var, bg="#f4f6f8").grid(row=7, column=0, columnspan=2, sticky="w", padx=4, pady=4)
        tk.Label(form, text="Edad:", bg="#f4f6f8").grid(row=8, column=0, sticky="w", padx=4, pady=4)
        tk.Entry(form, textvariable=edad_var, width=22).grid(row=8, column=1, padx=4, pady=4)

        def crear():
            rol = rol_var.get()
            id_usuario = id_usuario_var.get().strip()
            cedula = cedula_var.get().strip()
            nombres = nombres_var.get().strip()
            apellidos = apellidos_var.get().strip()
            username = username_var.get().strip()
            contrasena = contrasena_var.get().strip()
            edad = int(edad_var.get())
            discapacidad = bool(discapacidad_var.get())

            if not all([id_usuario, cedula, nombres, apellidos, username, contrasena]):
                messagebox.showwarning("Datos incompletos", "Complete todos los campos obligatorios.")
                return

            if self.repo_usuarios.encontrar_por_username(username):
                messagebox.showerror("Usuario existente", "Ya existe un usuario con ese username.")
                return

            if not id_usuario:
                messagebox.showwarning("ID requerido", "Ingrese un ID para el usuario.")
                return


            # Registro mínimo por rol.
            if rol == "Administrador":
                obj = Administrador(id_usuario=id_usuario, cedula=cedula, nombres=nombres, apellidos=apellidos, correo="", telefono="", estado="Activo", contraseña=contrasena, cargo="Administrador")
            elif rol == "Decano":
                obj = Decano(id_usuario=id_usuario, cedula=cedula, nombres=nombres, apellidos=apellidos, correo="", telefono="", estado="Activo", contraseña=contrasena, facultad="", anios_cargo=0, titulo="")
            elif rol == "Docente":
                obj = Docente(id_usuario=id_usuario, cedula=cedula, nombres=nombres, apellidos=apellidos, correo="", telefono="", estado="Activo", contraseña=contrasena, titulo="", especialidad="")
            else:
                obj = Estudiante(id_usuario=id_usuario, cedula=cedula, nombres=nombres, apellidos=apellidos, correo="", telefono="", estado="Activo", contraseña=contrasena, edad=edad, discapacidad=discapacidad)

            obj.username = username  # tipo: ignore[attr-defined]
            obj.activo = True  # tipo: ignore[attr-defined]

            self.repo_usuarios.agregar({
                "username": username,
                "contrasena": contrasena,
                "id_usuario": id_usuario,
                "cedula": cedula,
                "nombres": nombres,
                "apellidos": apellidos,
                "correo": "",
                "telefono": "",
                "estado": "Activo",
                "rol": rol,
                "activo": True,
                "edad": edad,
                "discapacidad": discapacidad,
            })

            # Solo guardamos en repo_estudiantes si es rol Estudiante.
            if rol == "Estudiante":
                self.repo_estudiantes.agregar({
                    "id_usuario": id_usuario,
                    "cedula": cedula,
                    "nombres": nombres,
                    "apellidos": apellidos,
                    "edad": edad,
                    "discapacidad": discapacidad,
                })

            self.gestion_usuario.registrar_usuario(obj)

            messagebox.showinfo("Cuenta creada", "La cuenta fue creada correctamente. Inicie sesión.")
            self.mostrar_login()

        tk.Button(form, text="Crear cuenta", command=crear, bg="#0b1f3a", fg="white", relief="flat").grid(row=9, column=0, columnspan=2, pady=(10, 0))

        tk.Button(self.panel_central, text="Volver", command=self.mostrar_login, bg="#123a66", fg="white", relief="flat").pack(anchor="e", padx=12, pady=10)

    def mostrar_login(self) -> None:

        for w in self.panel_central.winfo_children():
            w.destroy()

        tk.Label(
            self.panel_central,
            text="Iniciar sesión",
            font=("Segoe UI", 18, "bold"),
            bg="#f4f6f8",
            fg="#0b1f3a",
        ).pack(anchor="w")

        form = tk.Frame(self.panel_central, bg="#f4f6f8")
        form.pack(anchor="w", pady=14)

        tk.Label(form, text="Usuario:", bg="#f4f6f8").grid(row=0, column=0, sticky="w", padx=6, pady=6)
        usuario_var = tk.StringVar()
        tk.Entry(form, textvariable=usuario_var, width=28).grid(row=0, column=1, padx=6, pady=6)

        tk.Label(form, text="Contraseña:", bg="#f4f6f8").grid(row=1, column=0, sticky="w", padx=6, pady=6)
        pass_var = tk.StringVar()
        tk.Entry(form, textvariable=pass_var, show="*", width=28).grid(row=1, column=1, padx=6, pady=6)

        def mostrar_registro_por_rol():
            self._render_registro_cuenta()



        tk.Button(

            form,
            text="¿No tienes cuenta? Crear",
            command=mostrar_registro_por_rol,
            bg="#ffffff",
            fg="#0b1f3a",
            font=("Segoe UI", 9, "bold"),
            relief="flat",
        ).grid(row=3, column=0, columnspan=2, pady=(6, 0))


        def intentar():
            username = usuario_var.get().strip()
            contrasena = pass_var.get().strip()
            if not username or not contrasena:
                messagebox.showwarning("Datos incompletos", "Ingrese usuario y contraseña.")
                return

            if self.gestion_usuario.iniciar_sesion(username, contrasena):
                self.usuario_activo = self.gestion_usuario.usuario_activo
                rol = self.usuario_activo.get_rol() if hasattr(self.usuario_activo, "get_rol") else self.usuario_activo.mostrar_rol()  # tipo: ignore[attr-defined]
                messagebox.showinfo("Acceso concedido", f"Bienvenido ({rol}).")
                self._abrir_seccion_por_rol(rol)
            else:
                messagebox.showerror("Acceso denegado", "Usuario o contraseña inválidos o desactivados.")



        tk.Button(
            form,
            text="Ingresar",
            command=intentar,
            bg="#0b1f3a",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            padx=12,
            pady=6,
            relief="flat",
        ).grid(row=2, column=0, columnspan=2, pady=(14, 6))

    def _abrir_seccion_por_rol(self, rol: str) -> None:
        # Administración del acceso según rol.
        if rol == "Administrador":
            self.mostrar_seccion_estudiantes()
        elif rol == "Decano":
            self.mostrar_seccion_matriculas()
        elif rol == "Docente":
            self.mostrar_seccion_asistencia()
        else:
            self.mostrar_seccion_evaluaciones()

    def cerrar_sesion(self) -> None:
        self.gestion_usuario.cerrar_sesion()
        self.usuario_activo = None
        self._render_contenido_vacio("Iniciar sesión")


    # ── Validación rol ──────────────────────────────────────────────
    def _requiere_inicio(self) -> bool:
        if not self.usuario_activo:
            messagebox.showwarning("Sesión requerida", "Inicie sesión primero.")
            return False
        return True

    # ── Estudiantes ─────────────────────────────────────────────────
    def mostrar_seccion_estudiantes(self) -> None:
        if not self._requiere_inicio():
            return

        for w in self.panel_central.winfo_children():
            w.destroy()

        tk.Label(
            self.panel_central,
            text="Estudiantes",
            font=("Segoe UI", 18, "bold"),
            bg="#f4f6f8",
            fg="#0b1f3a",
        ).pack(anchor="w")

        cont = tk.Frame(self.panel_central, bg="#f4f6f8")
        cont.pack(fill="both", expand=True, pady=10)

        left = tk.Frame(cont, bg="#f4f6f8")
        left.pack(side="left", fill="y", padx=(0, 16))

        # Form de alta
        form = tk.LabelFrame(left, text="Registrar estudiante", bg="#f4f6f8", padx=10, pady=10)
        form.pack(anchor="w")

        cedula_var = tk.StringVar()
        nombres_var = tk.StringVar()
        apellidos_var = tk.StringVar()
        edad_var = tk.IntVar(value=19)
        username_var = tk.StringVar()
        pass_var = tk.StringVar()

        def grid_row(r, label, entry_widget):
            tk.Label(form, text=label, bg="#f4f6f8").grid(row=r, column=0, sticky="w", padx=4, pady=4)
            entry_widget.grid(row=r, column=1, padx=4, pady=4)

        grid_row(0, "Cédula:", tk.Entry(form, textvariable=cedula_var, width=24))
        grid_row(1, "Nombres:", tk.Entry(form, textvariable=nombres_var, width=24))
        grid_row(2, "Apellidos:", tk.Entry(form, textvariable=apellidos_var, width=24))
        grid_row(3, "Edad:", tk.Entry(form, textvariable=edad_var, width=24))
        grid_row(4, "Username:", tk.Entry(form, textvariable=username_var, width=24))
        grid_row(5, "Contraseña:", tk.Entry(form, textvariable=pass_var, show="*", width=24))

        def registrar():
            cedula = cedula_var.get().strip()
            nombres = nombres_var.get().strip()
            apellidos = apellidos_var.get().strip()
            username = username_var.get().strip()
            contrasena = pass_var.get().strip()
            edad = int(edad_var.get())

            if not cedula or not nombres or not apellidos or not username or not contrasena:
                messagebox.showwarning("Datos incompletos", "Complete todos los campos requeridos.")
                return

            # id simple basado en timestamp.
            id_usuario = f"EST{int(date.today().strftime('%Y%m%d'))}{len(self.repo_estudiantes.listar()) + 1}"

            estudiante_obj = Estudiante(
                id_usuario=id_usuario,
                cedula=cedula,
                nombres=nombres,
                apellidos=apellidos,
                correo="",
                telefono="",
                estado="Activo",
                contraseña=contrasena,
                edad=edad,
                discapacidad=False,
            )
            estudiante_obj.username = username  # tipo: ignore[attr-defined]
            estudiante_obj.activo = True  # tipo: ignore[attr-defined]

            # Persistencia (usuarios + estudiantes)
            self.repo_usuarios.agregar(
                {
                    "username": username,
                    "contrasena": contrasena,
                    "id_usuario": id_usuario,
                    "cedula": cedula,
                    "nombres": nombres,
                    "apellidos": apellidos,
                    "correo": "",
                    "telefono": "",
                    "estado": "Activo",
                    "rol": "Estudiante",
                    "activo": True,
                    "edad": edad,
                    "discapacidad": False,
                }
            )
            self.repo_estudiantes.agregar(
                {
                    "id_usuario": id_usuario,
                    "cedula": cedula,
                    "nombres": nombres,
                    "apellidos": apellidos,
                    "edad": edad,
                    "discapacidad": False,
                }
            )

            self.gestion_usuario.registrar_usuario(estudiante_obj)
            messagebox.showinfo("Registro exitoso", "Estudiante registrado y disponible en el sistema.")
            self.mostrar_seccion_estudiantes()

        tk.Button(form, text="Registrar", command=registrar, bg="#0b1f3a", fg="white", relief="flat").grid(
            row=6, column=0, columnspan=2, pady=(10, 0)
        )

        # Tabla estudiantes
        tabla = ttk.Treeview(cont, columns=("id", "cedula", "nombres", "apellidos", "edad"), show="headings", height=18)
        for col, txt, w in [
            ("id", "ID", 90),
            ("cedula", "Cédula", 110),
            ("nombres", "Nombres", 180),
            ("apellidos", "Apellidos", 180),
            ("edad", "Edad", 70),
        ]:
            tabla.heading(col, text=txt)
            tabla.column(col, width=w, anchor="w")
        tabla.pack(side="left", fill="both", expand=True)

        for e in self.repo_estudiantes.listar():
            tabla.insert("", "end", values=(e.get("id_usuario", ""), e.get("cedula", ""), e.get("nombres", ""), e.get("apellidos", ""), e.get("edad", "")))

    # ── Matrículas ────────────────────────────────────────────────
    def mostrar_seccion_matriculas(self) -> None:
        if not self._requiere_inicio():
            return

        for w in self.panel_central.winfo_children():
            w.destroy()

        tk.Label(self.panel_central, text="Matrículas", font=("Segoe UI", 18, "bold"), bg="#f4f6f8", fg="#0b1f3a").pack(anchor="w")

        cont = tk.Frame(self.panel_central, bg="#f4f6f8")
        cont.pack(fill="both", expand=True, pady=10)

        left = tk.Frame(cont, bg="#f4f6f8")
        left.pack(side="left", fill="y", padx=(0, 16))

        form = tk.LabelFrame(left, text="Matricular a estudiante", bg="#f4f6f8", padx=10, pady=10)
        form.pack(anchor="w")

        estudiante_var = tk.StringVar()
        fechas_var = tk.StringVar(value=str(date.today()))

        # Lista de IDs existentes
        estudiantes = self.repo_estudiantes.listar()
        opciones = [f"{e.get('id_usuario')} - {e.get('nombres')} {e.get('apellidos')}" for e in estudiantes]
        if not opciones:
            opciones = ["(Sin estudiantes)" ]
        estudiante_var.set(opciones[0])

        tk.Label(form, text="Estudiante:", bg="#f4f6f8").grid(row=0, column=0, sticky="w", padx=4, pady=4)
        combo = ttk.Combobox(form, textvariable=estudiante_var, values=opciones, width=28, state="readonly")
        combo.grid(row=0, column=1, padx=4, pady=4)

        tk.Label(form, text="Fecha:", bg="#f4f6f8").grid(row=1, column=0, sticky="w", padx=4, pady=4)
        tk.Entry(form, textvariable=fechas_var, width=28).grid(row=1, column=1, padx=4, pady=4)

        def matricular():
            if not estudiantes:
                messagebox.showwarning("Sin estudiantes", "Registre primero un estudiante.")
                return

            seleccion = estudiante_var.get().split("-")[0].strip()
            est = next((x for x in estudiantes if x.get("id_usuario") == seleccion), None)
            if not est:
                messagebox.showerror("Error", "Estudiante inválido.")
                return

            try:
                # Guarda fecha como string para evitar acoplar formatos.
                fecha_str = fechas_var.get().strip()
                if not fecha_str:
                    fecha_str = str(date.today())
            except Exception:
                fecha_str = str(date.today())

            # Creamos objeto Estudiante y Matricula.
            est_obj = Estudiante(
                id_usuario=est.get("id_usuario", ""),
                cedula=est.get("cedula", ""),
                nombres=est.get("nombres", ""),
                apellidos=est.get("apellidos", ""),
                correo="",
                telefono="",
                estado="Activo",
                contraseña="",
                edad=est.get("edad", 0),
                discapacidad=est.get("discapacidad", False),
            )

            matricula = Matricula(codigo="", estudiante=est_obj, curso=self._curso_demo, periodo=self._curso_demo.periodo)

            self.repo_matriculas.agregar(
                {
                    "id_matricula": matricula.id,
                    "id_estudiante": est_obj.id_usuario,
                    "curso": self._curso_demo.nombre,
                    "periodo": getattr(self._curso_demo.periodo, "nombre", ""),
                    "fecha_matricula": fecha_str,
                    "estado": matricula.estado,
                }
            )
            messagebox.showinfo("Matrícula creada", "Se registró la matrícula de nivelación.")
            self.mostrar_seccion_matriculas()

        tk.Button(form, text="Crear matrícula", command=matricular, bg="#0b1f3a", fg="white", relief="flat").grid(
            row=2, column=0, columnspan=2, pady=(10, 0)
        )

        # Tabla matrículas
        tabla = ttk.Treeview(cont, columns=("id", "estudiante", "curso", "periodo", "fecha", "estado"), show="headings", height=18)
        for col, txt, w in [
            ("id", "ID", 70),
            ("estudiante", "Estudiante", 260),
            ("curso", "Curso", 240),
            ("periodo", "Periodo", 110),
            ("fecha", "Fecha", 110),
            ("estado", "Estado", 90),
        ]:
            tabla.heading(col, text=txt)
            tabla.column(col, width=w, anchor="w")
        tabla.pack(side="left", fill="both", expand=True)

        for m in self.repo_matriculas.listar():
            est = next((x for x in estudiantes if x.get("id_usuario") == m.get("id_estudiante")), None)
            nombre_est = ""
            if est:
                nombre_est = f"{est.get('nombres','')} {est.get('apellidos','')}"
            tabla.insert(
                "",
                "end",
                values=(m.get("id_matricula", ""), nombre_est, m.get("curso", ""), m.get("periodo", ""), m.get("fecha_matricula", ""), m.get("estado", "")),
            )

    # ── Asistencia ────────────────────────────────────────────────
    def mostrar_seccion_asistencia(self) -> None:
        if not self._requiere_inicio():
            return

        for w in self.panel_central.winfo_children():
            w.destroy()

        tk.Label(self.panel_central, text="Asistencia", font=("Segoe UI", 18, "bold"), bg="#f4f6f8", fg="#0b1f3a").pack(anchor="w")

        cont = tk.Frame(self.panel_central, bg="#f4f6f8")
        cont.pack(fill="both", expand=True, pady=10)

        left = tk.Frame(cont, bg="#f4f6f8")
        left.pack(side="left", fill="y", padx=(0, 16))

        form = tk.LabelFrame(left, text="Registrar asistencia", bg="#f4f6f8", padx=10, pady=10)
        form.pack(anchor="w")

        fecha_var = tk.StringVar(value=str(date.today()))

        tk.Label(form, text="Fecha:", bg="#f4f6f8").grid(row=0, column=0, sticky="w", padx=4, pady=4)
        tk.Entry(form, textvariable=fecha_var, width=28).grid(row=0, column=1, padx=4, pady=4)

        tk.Label(form, text="Estudiante:", bg="#f4f6f8").grid(row=1, column=0, sticky="w", padx=4, pady=4)

        estudiantes = self.repo_estudiantes.listar()
        opciones = [f"{e.get('id_usuario')} - {e.get('nombres')} {e.get('apellidos')}" for e in estudiantes]
        if not opciones:
            opciones = ["(Sin estudiantes)"]
        estudiante_var = tk.StringVar(value=opciones[0])
        combo = ttk.Combobox(form, textvariable=estudiante_var, values=opciones, width=28, state="readonly")
        combo.grid(row=1, column=1, padx=4, pady=4)

        estado_var = tk.StringVar(value="Presente")
        tk.Label(form, text="Estado:", bg="#f4f6f8").grid(row=2, column=0, sticky="w", padx=4, pady=4)
        ttk.Combobox(form, textvariable=estado_var, values=["Presente", "Ausente"], width=26, state="readonly").grid(
            row=2, column=1, padx=4, pady=4
        )

        def guardar_asistencia():
            if not estudiantes:
                messagebox.showwarning("Sin estudiantes", "Registre primero un estudiante.")
                return

            seleccion = estudiante_var.get().split("-")[0].strip()
            est = next((x for x in estudiantes if x.get("id_usuario") == seleccion), None)
            if not est:
                messagebox.showerror("Error", "Estudiante inválido.")
                return

            fecha_str = fecha_var.get().strip() or str(date.today())
            asistencia_obj = Asistencia(id_asistencia=len(self.repo_asistencias.listar()) + 1, curso=self._curso_demo, fecha=fecha_str, docente=None)
            est_obj = Estudiante(
                id_usuario=est.get("id_usuario", ""),
                cedula=est.get("cedula", ""),
                nombres=est.get("nombres", ""),
                apellidos=est.get("apellidos", ""),
                correo="",
                telefono="",
                estado="Activo",
                contraseña="",
                edad=est.get("edad", 0),
                discapacidad=est.get("discapacidad", False),
            )

            detalle = DetalleAsistencia(est_obj, asistencia_obj, estado=estado_var.get(), observacion="")
            asistencia_obj.agregar_detalle(detalle)
            asistencia_obj.cerrar_asistencia()

            # JSON por tipo: guardamos asistencia por registro detalle simple.
            self.repo_asistencias.agregar(
                {
                    "id_asistencia": asistencia_obj.id_asistencia,
                    "fecha": fecha_str,
                    "curso": self._curso_demo.nombre,
                    "id_estudiante": est_obj.id_usuario,
                    "estado": estado_var.get(),
                    "observacion": detalle.observacion,
                }
            )
            messagebox.showinfo("Asistencia registrada", "Se guardó el registro de asistencia.")
            self.mostrar_seccion_asistencia()

        tk.Button(form, text="Guardar", command=guardar_asistencia, bg="#0b1f3a", fg="white", relief="flat").grid(
            row=3, column=0, columnspan=2, pady=(10, 0)
        )

        tabla = ttk.Treeview(cont, columns=("id", "fecha", "curso", "estudiante", "estado"), show="headings", height=18)
        for col, txt, w in [
            ("id", "ID", 60),
            ("fecha", "Fecha", 110),
            ("curso", "Curso", 240),
            ("estudiante", "Estudiante", 260),
            ("estado", "Estado", 90),
        ]:
            tabla.heading(col, text=txt)
            tabla.column(col, width=w, anchor="w")
        tabla.pack(side="left", fill="both", expand=True)

        for a in self.repo_asistencias.listar():
            est = next((x for x in estudiantes if x.get("id_usuario") == a.get("id_estudiante")), None)
            nombre_est = ""
            if est:
                nombre_est = f"{est.get('nombres','')} {est.get('apellidos','')}"
            tabla.insert(
                "",
                "end",
                values=(a.get("id_asistencia", ""), a.get("fecha", ""), a.get("curso", ""), nombre_est, a.get("estado", "")),
            )

    # ── Evaluaciones / Notas (MVP) ────────────────────────────────
    def mostrar_seccion_evaluaciones(self) -> None:
        if not self._requiere_inicio():
            return

        for w in self.panel_central.winfo_children():
            w.destroy()

        tk.Label(self.panel_central, text="Evaluaciones", font=("Segoe UI", 18, "bold"), bg="#f4f6f8", fg="#0b1f3a").pack(anchor="w")

        cont = tk.Frame(self.panel_central, bg="#f4f6f8")
        cont.pack(fill="both", expand=True, pady=10)

        left = tk.Frame(cont, bg="#f4f6f8")
        left.pack(side="left", fill="y", padx=(0, 16))

        form = tk.LabelFrame(left, text="Registrar nota (MVP)", bg="#f4f6f8", padx=10, pady=10)
        form.pack(anchor="w")

        estudiantes = self.repo_estudiantes.listar()
        opciones = [f"{e.get('id_usuario')} - {e.get('nombres')} {e.get('apellidos')}" for e in estudiantes]
        if not opciones:
            opciones = ["(Sin estudiantes)"]

        estudiante_var = tk.StringVar(value=opciones[0])
        tk.Label(form, text="Estudiante:", bg="#f4f6f8").grid(row=0, column=0, sticky="w", padx=4, pady=4)
        ttk.Combobox(form, textvariable=estudiante_var, values=opciones, width=28, state="readonly").grid(
            row=0, column=1, padx=4, pady=4
        )

        tk.Label(form, text="Evaluación:", bg="#f4f6f8").grid(row=1, column=0, sticky="w", padx=4, pady=4)
        eval_var = tk.StringVar(value="Parcial 1")
        tk.Entry(form, textvariable=eval_var, width=28).grid(row=1, column=1, padx=4, pady=4)

        tk.Label(form, text="Puntaje (0-100):", bg="#f4f6f8").grid(row=2, column=0, sticky="w", padx=4, pady=4)
        punt_var = tk.DoubleVar(value=90.0)
        tk.Entry(form, textvariable=punt_var, width=28).grid(row=2, column=1, padx=4, pady=4)

        def registrar_nota():
            if not estudiantes:
                messagebox.showwarning("Sin estudiantes", "Registre primero un estudiante.")
                return

            seleccion = estudiante_var.get().split("-")[0].strip()
            est = next((x for x in estudiantes if x.get("id_usuario") == seleccion), None)
            if not est:
                messagebox.showerror("Error", "Estudiante inválido.")
                return

            puntaje = float(punt_var.get())
            if puntaje < 0 or puntaje > 100:
                messagebox.showwarning("Valor inválido", "El puntaje debe estar entre 0 y 100.")
                return

            # Guardamos como evaluación simple; no instanciamos Examen/Escrito en esta versión.
            self.repo_evaluaciones.agregar(
                {
                    "id_evaluacion": len(self.repo_evaluaciones.listar()) + 1,
                    "curso": self._curso_demo.nombre,
                    "periodo": getattr(self._curso_demo.periodo, "nombre", ""),
                    "id_estudiante": est.get("id_usuario"),
                    "evaluacion": eval_var.get().strip() or "Evaluación",
                    "puntaje": puntaje,
                    "nota_sobre_10": round((puntaje / 100) * 10, 2),
                    "fecha": str(date.today()),
                }
            )
            messagebox.showinfo("Nota registrada", "Se guardó la nota.")
            self.mostrar_seccion_evaluaciones()

        tk.Button(form, text="Guardar nota", command=registrar_nota, bg="#0b1f3a", fg="white", relief="flat").grid(
            row=3, column=0, columnspan=2, pady=(10, 0)
        )

        tabla = ttk.Treeview(cont, columns=("id", "estudiante", "evaluacion", "puntaje", "nota"), show="headings", height=18)
        for col, txt, w in [
            ("id", "ID", 60),
            ("estudiante", "Estudiante", 260),
            ("evaluacion", "Evaluación", 200),
            ("puntaje", "Puntaje", 110),
            ("nota", "Nota/10", 90),
        ]:
            tabla.heading(col, text=txt)
            tabla.column(col, width=w, anchor="w")
        tabla.pack(side="left", fill="both", expand=True)

        for ev in self.repo_evaluaciones.listar():
            est = next((x for x in estudiantes if x.get("id_usuario") == ev.get("id_estudiante")), None)
            nombre_est = ""
            if est:
                nombre_est = f"{est.get('nombres','')} {est.get('apellidos','')}"
            tabla.insert(
                "",
                "end",
                values=(
                    ev.get("id_evaluacion", ""),
                    nombre_est,
                    ev.get("evaluacion", ""),
                    ev.get("puntaje", ""),
                    ev.get("nota_sobre_10", ""),
                ),
            )

    # ── Reportes ───────────────────────────────────────────────────
    def mostrar_seccion_reportes(self) -> None:
        if not self._requiere_inicio():
            return

        for w in self.panel_central.winfo_children():
            w.destroy()

        tk.Label(self.panel_central, text="Reportes", font=("Segoe UI", 18, "bold"), bg="#f4f6f8", fg="#0b1f3a").pack(anchor="w")

        cont = tk.Frame(self.panel_central, bg="#f4f6f8")
        cont.pack(fill="both", expand=True, pady=10)

        arriba = tk.Frame(cont, bg="#f4f6f8")
        arriba.pack(anchor="w")

        opciones = ["estudiante", "curso", "calificacion"]
        rol_var = tk.StringVar(value=opciones[0])
        ttk.Combobox(arriba, textvariable=rol_var, values=opciones, width=18, state="readonly").pack(side="left", padx=(0, 10))

        def generar():
            # MVP: generamos un texto desde los reportes existentes.
            tipo = rol_var.get()
            if tipo == "estudiante":
                estudiantes = self.repo_estudiantes.listar()
                if not estudiantes:
                    messagebox.showwarning("Sin datos", "No hay estudiantes registrados.")
                    return
                est = estudiantes[0]
                # Construimos objeto mínimo para el reporte.
                est_obj = Estudiante(
                    id_usuario=est.get("id_usuario", ""),
                    cedula=est.get("cedula", ""),
                    nombres=est.get("nombres", ""),
                    apellidos=est.get("apellidos", ""),
                    correo="",
                    telefono="",
                    estado="Activo",
                    contraseña="",
                    edad=est.get("edad", 0),
                    discapacidad=est.get("discapacidad", False),
                )
                rep = ReporteFactory.crear_reporte("estudiante", est_obj)
                txt = rep.generar()
            elif tipo == "curso":
                rep = ReporteFactory.crear_reporte("curso", self._curso_demo)
                txt = rep.generar()
            else:
                rep = ReporteFactory.crear_reporte("calificacion", {"nota": 0})
                txt = rep.generar() if hasattr(rep, "generar") else "Reporte no disponible"

            self._mostrar_texto_reportes(txt)

        tk.Button(arriba, text="Generar", command=generar, bg="#0b1f3a", fg="white", relief="flat").pack(side="left")

        self.texto = tk.Text(cont, height=18, font=("Consolas", 10))
        self.texto.pack(fill="both", expand=True, pady=(12, 0))

    def _mostrar_texto_reportes(self, texto: str) -> None:
        self.texto.delete("1.0", "end")
        self.texto.insert("1.0", texto)

    # ── Inicio de la ventana ───────────────────────────────────────
    def ejecutar(self) -> None:
        self.ventana.mainloop()


def iniciar_gui() -> None:
    ventana = tk.Tk()
    app = AppSistemaNivelacion(ventana)
    app.ejecutar()


if __name__ == "__main__":
    iniciar_gui()

