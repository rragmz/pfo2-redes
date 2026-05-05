# Sistema de Gestión de Tareas con API y Base de Datos
 
Servidor REST con registro de usuarios, login y tareas. Usa Flask, SQLite y bcrypt.
 
## Archivos
 
```
├── server.py
├── client.py
├── requirements.txt 
└── images/
    ├── 1_registro_ok.png
    ├── 2_usuario_existente.png
    ├── 3_error_registro.png
    ├── 4_login_correcto.png
    ├── 5_faltan_datos_login.png
    ├── 6_error_login.png
    └── 7_tareas.png
```
 
## Endpoints
 
| Método | Ruta | Descripción |
|--------|------|-------------|
| POST | `/registro` | Registra un nuevo usuario |
| POST | `/login` | Verifica credenciales |
| GET | `/tareas` | Muestra página HTML de bienvenida |
 
**Body esperado para `/registro` y `/login`:**
```json
{
  "usuario": "rocio",
  "contraseña": "1234"
}
```
 
## Instalación y ejecución
 
```bash
# Clonar el repo
git clone https://github.com/tu-usuario/tu-repo.git
cd tu-repo
 
# Crear entorno virtual
python -m venv venv
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows
 
# Instalar dependencias
pip install -r requirements.txt
 
# Ejecutar el servidor
python server.py
```
 
El servidor corre en `http://127.0.0.1:5000`
 
Para probar el cliente:
```bash
python client.py
```
 
## Capturas de pantalla
 
### Registro exitoso
![Registro ok](images/1_registro_ok.png)
 
### El usuario ya existe
![Usuario existente](images/2_usuario_existente.png)
 
### Error en en registro
![Error registro](images/3_error_registro.png)
 
### Login correcto
![Login correcto](images/4_login_correcto.png)
 
### Faltan datos en login
![Faltan datos](images/5_faltan_datos_login.png)
 
### Credenciales incorrectas
![Error login](images/6_error_login.png)
 
### Vista de tareas
![Tareas](images/7_tareas.png)
 
## Respuestas conceptuales
 
### ¿Por qué hashear contraseñas?
 
El hasheo de contraseñas trae consigo seguridad. Nunca se deben guardar contraseñas en texto plano ya que si la base de datos es comprometida, el o los atacantes tendrían acceso completo a todas las cuentas. El hasheo es unidireccional, es decir, no se puede deshacer el hasheo.
 
`bcrypt` aplica un hash unidireccional con salt (un dato aleatorio único por usuario). Es uno de los algoritmos más utilizados en la actualidad y está diseñado para ser lento adrede y así evitar los ataques de fuerza bruta. La verificación se hace comparando hashes, nunca desencriptando.
 
### Ventajas de SQLite en este proyecto
 
Las ventajas de SQLite en este proyecto son que no requiere instalar ni configurar un servidor de base de datos aparte y todo se guarda en un único archivo `.db`. Además, Python incluye el módulo `sqlite3` en su librería estándar, por lo que no es necesario instalar dependencias extras.
