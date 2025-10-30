# Ejercicio Educativo: Robo de Credenciales

⚠️ **IMPORTANTE: Este proyecto es únicamente para fines educativos. No usar con intenciones maliciosas.**

## Descripción

Este proyecto simula una página de login de Facebook para demostrar cómo funcionan los ataques de phishing y robo de credenciales. 

## Características

- **Página de login clonada**: Réplica visual de Facebook
- **Captura de credenciales**: Guarda email, contraseña, timestamp, IP y user agent
- **Backend Flask**: Servidor simple que procesa las credenciales
- **Archivo JSON**: Almacena todas las credenciales capturadas
- **Endpoint de visualización**: Ver credenciales capturadas en `/captured`

## Instalación

1. Instalar Flask:
```bash
pip install flask
```

2. Ejecutar la aplicación:
```bash
python app.py
```

3. Abrir en navegador:
```
http://localhost:5000
```

## Estructura del Proyecto

```
Robo_hacking/
├── app.py                  # Servidor Flask
├── templates/
│   └── login.html         # Página de login falsa
├── static/
│   ├── style.css          # Estilos CSS
│   └── script.js          # Funcionalidad JavaScript
├── credentials.json       # Credenciales capturadas (se crea automáticamente)
└── README.md
```

## Endpoints

- `/` - Página de login falsa
- `/login` - Procesa las credenciales (POST)
- `/captured` - Muestra credenciales capturadas (JSON)

## Uso en Clase

### Demostración:
1. Ejecutar el servidor
2. Mostrar la página de login
3. Ingresar credenciales de prueba (ej: `test@test.com` / `password123`)
4. Visitar `/captured` para ver los datos capturados

### Puntos de Aprendizaje:
- Cómo se ven los ataques de phishing
- Importancia de verificar URLs
- Datos que pueden ser capturados
- Medidas de prevención

## Prevención

Enseña a tus estudiantes a:
- ✅ Verificar siempre la URL en la barra de direcciones
- ✅ Usar autenticación de dos factores
- ✅ No hacer clic en enlaces sospechosos
- ✅ Verificar certificados SSL (HTTPS)
- ✅ Usar gestores de contraseñas

## Aspectos Legales

- Solo usar en entornos controlados
- Con fines educativos exclusivamente
- Obtener consentimiento explícito de participantes
- No distribuir para uso malicioso

## Licencia

Proyecto educativo - Usar responsablemente
