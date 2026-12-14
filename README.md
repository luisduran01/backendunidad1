# Evaluación Sumativa 2: Programación Backend (Django)
**Asignatura:** Programación Back End (TI3041)  
**Institución:** INACAP  
**Caso desarrollado:** **Caso 2 - Aplicación de Control de Venta e Inventario**

---

## 📌 Descripción del Proyecto
Aplicación web desarrollada en el framework **Django (arquitectura Modelo-Vista-Plantilla / MVT)** para la gestión y digitalización de productos, control de existencias (stock), emisión de boletas y administración de clientes (habituales y ocasionales).

---

## 🎯 Cumplimiento de Requerimientos (Caso 2)
- **Gestión de Productos:**
  - Registro de productos con: `nombre`, `código` (único), `precio`, `stock / cantidad` y `descripción`.
  - Actualización directa de stock (sumar existencias o fijar valor) y eliminación de productos con confirmación.
  - Listado de productos disponibles con indicadores visuales de disponibilidad (`Disponible`, `Stock Crítico`, `Agotado`).
- **Control de Ventas y Emisión de Boletas:**
  - Registro de ventas asociadas a un RUT de comprador.
  - Validación del RUT chileno mediante algoritmo de **Módulo 11** y control de formato.
  - Disminución automática del stock al concretar una venta y validación de inventario suficiente mediante estructuras de decisión (`if / elif / else`).
- **Gestión Condicional de Clientes:**
  - **Cliente Habitual:** Si el cliente consiente guardar sus datos, se solicita nombre, correo electrónico y teléfono de contacto.
  - **Cliente Ocasional:** En caso de que no desee registrarse como habitual, solo se solicita el RUT para la emisión de la boleta.
- **Historial, reportes e impresión:**
  - Módulo de historial de boletas emitidas con cálculo de totales y montos recaudados.
  - Filtros por RUT, boleta y rango de fechas, con paginación.
  - Vista e impresión de Boleta Electrónica detallada.

## Administración y producción

El proyecto activo usa `core.settings` y `core.wsgi`. Django Admin incluye búsquedas por producto, cliente, RUT y boleta, filtros de stock y fecha, exportación CSV, acciones e inline de detalles de venta.

En desarrollo se puede usar SQLite. Para producción se configura PostgreSQL (Supabase o un PaaS) con las variables `host`, `port`, `database`, `user` y `password`. `SECRET_KEY`, `DEBUG` y `ALLOWED_HOSTS` también se leen desde el entorno; consulta `.env.example` como plantilla y nunca publiques un `.env` real.

## API REST, JWT y cliente ES03

La API está disponible bajo `/api/` y exige autenticación JWT para los ViewSets:

URL pública configurada para el despliegue: `https://backendunidad1.vercel.app/api/`.

- `GET|POST /api/productos/`
- `GET|PUT|PATCH|DELETE /api/productos/<id>/`
- `GET|POST /api/clientes/`
- `GET|PUT|PATCH|DELETE /api/clientes/<id>/`
- `GET|POST /api/ventas/`
- `GET|PUT|PATCH|DELETE /api/ventas/<id>/`
- `GET|POST /api/detalles-venta/`
- `POST Py - m pip install django` para obtener tokens
- `POST /api/token/refresh/` para renovar el access token

El cliente web de la evaluación está disponible en `/api-cliente/`. Inicia sesión con un usuario creado mediante `python manage.py createsuperuser`; el cliente guarda el JWT y envía `Authorization: Bearer <token>` al consultar, crear o eliminar productos.

Para permitir el consumo desde otro dominio, define `CORS_ALLOWED_ORIGINS` como una lista separada por comas, por ejemplo `https://mi-cliente.example.com,http://localhost:3000`. Las previews y despliegues bajo `*.vercel.app` también se permiten mediante `CORS_ALLOWED_ORIGIN_REGEXES`; puedes reemplazar ese patrón con una lista separada por comas si necesitas restringirlos. No se habilitan todos los orígenes por defecto.

Ejemplo de autenticación y consulta:

```bash
curl -X POST http://127.0.0.1:8000/api/token/ -H "Content-Type: application/json" -d "{\"username\":\"admin\",\"password\":\"tu-clave\"}"
curl http://127.0.0.1:8000/api/productos/ -H "Authorization: Bearer ACCESS_TOKEN"
```

---

## 🛠️ Tecnologías y Paquetes Externos Utilizados
- **Python 3.10+ / 3.13 / 3.14**
- **Django 5.x / 6.x**
- **Paquete externo `django-crispy-forms` y `crispy-bootstrap5`:** Integración para renderizado limpio de formularios.
- **Bootstrap 5 & Bootstrap Icons:** Diseño responsivo y moderno.
- **PostgreSQL:** Base de datos recomendada para producción; SQLite queda solo como fallback local.
- **WhiteNoise:** Servicio de archivos estáticos para producción.

## 🎨 Skills para diseño frontend

El proyecto incluye las skills `hallmark` y `frontend-design` en `.agents/skills/`, para que GitHub Copilot pueda utilizarlas desde este workspace. Para instalarlas o restaurarlas:

```bash
npx skills add nutlope/hallmark --yes
npx skills add anthropics/skills --skill frontend-design --yes
```

El nombre correcto es `frontend-design` (no `frontend-desing`). La instalación global puede hacerse agregando `--global` o `-g`, pero la instalación del proyecto es la que deja las skills disponibles para este workspace.

---

## 🚀 Instrucciones de Instalación y Ejecución

### 1. Clonar el repositorio
```bash
git clone <URL_DEL_REPOSITORIO>
cd backendunidad1
```

### 2. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 3. Aplicar migraciones a la base de datos
```bash
python manage.py migrate
```

### 4. (Opcional) Cargar datos de prueba iniciales
Se incluye un comando personalizado para cargar productos, clientes y ventas de ejemplo:
```bash
python manage.py poblar_datos
```

### 5. Preparar estáticos y comprobar el proyecto

```bash
python manage.py check --deploy
python manage.py collectstatic --noinput
python manage.py test inventario
```

### 6. Iniciar el servidor de desarrollo
```bash
python manage.py runserver
```
Abra su navegador en: **http://127.0.0.1:8000/**

---

## ☁️ Despliegue en Vercel

1. Conecta el repositorio a Vercel y conserva `vercel.json`, que apunta a `core/wsgi.py`.
2. Configura en Vercel las variables de `.env.example`, incluyendo las credenciales PostgreSQL de Supabase.
3. Ejecuta las migraciones contra la base productiva: `python manage.py migrate`.
4. Revisa los logs de la función Python en Vercel para validar solicitudes y errores.

## 🧪 Ejecución de Pruebas Unitarias
Para verificar el correcto funcionamiento de todas las validaciones de negocio, estructuras de decisión y flujo de ventas:
```bash
python manage.py test inventario --settings=core.test_settings
```

## Evaluación Sumativa 4: IA y gráficos

### Características avanzadas

1. **Análisis de inventario con GroqCloud:** el cliente solicita el análisis desde el flujo
   protegido por JWT. Django toma productos y ventas reales, genera un snapshot, envía
   el contexto a Groq y valida/almacena un JSON con resumen, alertas y recomendaciones.
2. **Gráficos dinámicos con Chart.js:** el panel muestra existencias por producto y
   distribución disponible/crítico/agotado usando datos reales de la API. Los gráficos son
   responsive y se actualizan al recargar los datos.

### Endpoint de IA

```text
POST /api/ia/analizar-inventario/
Authorization: Bearer <access-token>
Content-Type: application/json
{}
```

Respuesta exitosa: `201`, con `resumen`, `alertas`, `recomendaciones`, `modelo`,
`creado_en` y métricas del snapshot. Respuesta sin clave: `503`. Respuesta externa
inválida o caída: `502`. El endpoint admite 5 solicitudes por usuario cada hora.

### Variables y credenciales

```dotenv
GROQ_API_KEY=<clave creada en GroqCloud>
GROQ_MODEL=openai/gpt-oss-20b
```

Nunca copie la clave al frontend ni la incluya en Git. Configure `GROQ_API_KEY` localmente
en `.env` y en los secretos del proveedor público. `backendunidad1/.env.example` contiene
solo nombres de variables y placeholders.

### Costos de IA

Para mantener el uso de IA sin costo, la cuenta de Groq debe permanecer en el plan Free,
que tiene límites de uso. El plan Developer es de pago por consumo. Aunque el identificador
`openai/gpt-oss-20b` incluye el nombre OpenAI, esta aplicación lo consulta mediante GroqCloud
y no utiliza la API de OpenAI. Revisa también los planes del proveedor de hosting y de la
base de datos: sus costos son independientes del código.

Consulta los [límites de uso](https://console.groq.com/docs/rate-limits) y la
[información de facturación de Groq](https://console.groq.com/docs/billing-faqs).

### Pruebas HTTP rápidas

```bash
# Inicio de sesión
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d "{\"username\":\"TU_USUARIO\",\"password\":\"TU_CLAVE\"}"

# Caso exitoso
curl -X POST http://127.0.0.1:8000/api/ia/analizar-inventario/ \
  -H "Authorization: Bearer TU_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d "{}"

# Caso error: credencial ausente o proveedor no disponible
curl -X POST http://127.0.0.1:8000/api/ia/analizar-inventario/ \
  -H "Authorization: Bearer TU_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d "{}"
```

### Chatbot conectado a datos reales

El asistente disponible en `llm/templates/llm/chatbot.html` está conectado a
`llm/views.py`. Requiere autenticación Django en `/llm/login/` o JWT Bearer en
`POST /llm/api/chat/`. Antes de llamar a Groq:

- consulta productos reales y las últimas 20 ventas;
- incluye inventario, valor en bodega y ventas recientes en el contexto;
- limita a 10 mensajes por usuario por hora;
- valida mensajes vacíos y longitud máxima;
- guarda pregunta, respuesta y snapshot en `ConversacionIA`;
- protege `GROQ_API_KEY` y no la expone al navegador.

Desde el cliente React, el panel **IA y análisis** incluye el botón **Abrir chatbot**
que abre el chat integrado y envía el JWT a `POST /llm/api/chat/`. La interfaz Django
en `/llm/` sigue disponible para sesiones iniciadas directamente en el backend.
Configura `GROQ_API_KEY` como variable de entorno del proyecto backend en Vercel.

### Arquitectura

```mermaid
flowchart LR
    U[Usuario] --> C[Cliente React]
    C -->|JWT Bearer| A[API Django REST]
    A -->|CRUD y stock| DB[(SQLite/PostgreSQL)]
    C -->|GET productos/ventas| A
    C -->|POST análisis IA| A
    A -->|Clave solo backend| G[GroqCloud]
    G -->|JSON validado| A
    A -->|Resultado almacenado| DB
    A -->|201/502/503| C
    C -->|Chart.js| V[Gráficos interactivos]
```

---

## 📂 Estructura del Proyecto
```text
backendunidad1/
├── manage.py
├── requirements.txt
├── README.md
├── core/
│   ├── settings.py           # Configuración general, paquetes externos y localización
│   ├── urls.py               # Enrutamiento principal
│   └── wsgi.py
├── inventario/
│   ├── models.py             # Modelos: Producto, Cliente, Venta, DetalleVenta
│   ├── forms.py              # Formularios con crispy-forms y validaciones
│   ├── validators.py         # Validador de RUT chileno (Módulo 11) y utilidades
│   ├── views.py              # Vistas con lógica de negocio y estructuras de decisión
│   ├── urls.py               # Rutas de la app
│   ├── admin.py              # Panel de administración de Django
│   ├── tests.py              # Pruebas unitarias automatizadas
│   ├── management/
│   │   └── commands/
│   │       └── poblar_datos.py # Carga de datos de prueba
│   └── templates/
│       └── inventario/
│           ├── base.html
│           ├── producto_list.html
│           ├── producto_detail.html
│           ├── producto_form.html
│           ├── producto_stock_form.html
│           ├── producto_confirm_delete.html
│           ├── venta_form.html
│           ├── venta_list.html
│           ├── venta_detail.html
│           └── cliente_list.html
```
