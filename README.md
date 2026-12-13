# Web Comercial NA

Sitio web corporativo desarrollado con **Django 5.1**, integrado con **Google reCAPTCHA** y **Resend** para el envío de formularios de contacto.

## Requisitos previos

- **Python** 3.10 o superior
- **Git**

---

## Instalación y configuración local

### 1. Clonar el repositorio

```bash
git clone [https://github.com/Eduardo-G0nzalez/WebcomercialNa.git](https://github.com/Eduardo-G0nzalez/WebcomercialNa.git)
cd WebcomercialNa
```

### 2. Crear y activar el entorno virtual

```bash
python -m venv venv
```

```bash
.\venv\Scripts\Activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno (.env)
Crea un archivo llamado .env en la raíz del proyecto (al mismo nivel que requirements.txt) y pega las credenciales proporcionadas por el administrador del proyecto:

```bash
SECRET_KEY=tu_secret_key
DEBUG=True
RECAPTCHA_PUBLIC_KEY=tu_recaptcha_public_key
RECAPTCHA_PRIVATE_KEY=tu_recaptcha_private_key
RESEND_API_KEY=tu_resend_api_key
RESEND_FROM_EMAIL=contacto@comercialna.cl
RESEND_TO_EMAIL=contacto@comercialna.cl
```

### 5. Ejecutar migraciones y levantar el servidor

```bash
cd comercial_na
```

```bash
python manage.py migrate
```

```bash
python manage.py runserver
```

Abre tu navegador en: http://127.0.0.1:8000/

### Notas adicionales

- **Panel de administración:** Para acceder a /admin, crea un superusuario localmente con:

    ```bash
    python manage.py createsuperuser
    ```

- **Seguridad:** Nunca subas el archivo .env ni la base de datos local db.sqlite3 al repositorio.