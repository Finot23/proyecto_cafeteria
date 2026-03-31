# Sistema de Gestión de Cafetería

Materia: Integración de Sistemas

Integrantes del Equipo:
- Marin Sanchez Jose Abraham
- Mateo Dorantes Andrés
- Perez Alvarado Adan
- Salinas Mata Luis Antonio

------

**NOTA: ES FUNDAMENTAL LEER ESTE DOCUMENTO PARA LA CORRECTA EJECUCIÓN Y PRUEBA DEL SISTEMA**

Este proyecto es una integración funcional basada en subsistemas REST. Se compone de 6 subsistemas independientes (uno trabaja como orquestador) que se comunican de forma bidireccional mediante mensajes JSON para procesar el ciclo de vida de un pedido de cafetería. 

Nuestro proyecto no requirio de una interfaz grafica ya que toda la integración se demuestra mediante un cliente programático en Python y se puede revisar la documentación Swagger.

## Requisitos Previos

- **Python 3.8** o superior.
- **Miniconda** 

## Configuración e Instalación

1. **Crear y activar el entorno virtual** desde tu terminal (Anaconda Prompt o CMD):
   ```bash
   conda create -n cafeteriaRest -y
   conda activate cafeteriaRest
   ```

2. **Instalar las dependencias del proyecto:**
   Asegúrate de estar en la carpeta raíz del proyecto y ejecuta:
   ```bash
   pip install fastapi uvicorn requests pydantic
   ```

## Ejecutar la Aplicación (Levantar los subsistemas)

Dado que es una arquitectura distribuida, **es necesario levantar los 6 servidores y posteriormente se ejecuta el cliente**. 

Debes abrir **6 terminales separadas**, asegurarte de que el entorno `cafeteriaRest` esté activado en cada una, y ejecutar los siguientes comandos en orden (estando dentro de la carpeta del proyecto):

**Terminal 1 Pedidos(Orquestador):**
```bash
uvicorn pedidos:app --port 8000
```

**Terminal 2 (Usuarios):**
```bash
uvicorn usuarios:app --port 8001
```

**Terminal 3 (Inventario):**
```bash
uvicorn inventario:app --port 8002
```

**Terminal 4 (Pagos):**
```bash
uvicorn pagos:app --port 8003
```

**Terminal 5 (Preparación):**
```bash
uvicorn preparacion:app --port 8004
```

**Terminal 6 (Notificaciones):**
```bash
uvicorn notificaciones:app --port 8005
```

## Ejecutar la Prueba de Integración (Cliente)

Una vez que los 6 servidores estén corriendo, abre una **séptima terminal** (con el entorno activado) y ejecuta nuestro cliente programático de prueba:

```bash
python cliente.py
```

Al ejecutarlo, la consola te mostrará el flujo completo y se podra ver en las otras 6 terminales cómo los sistemas "hablan" entre ellas en tiempo real:
1. Registra un cliente de prueba.
2. Consulta el stock inicial.
3. Envía un pedido exitoso y lo orquesta (valida, descuenta, cobra, prepara y notifica).
4. Consulta el historial del pedido guardado en el orquestador.
5. Se hace un ejemplo de reabastecer el inventario.
6. Consulta el inventario final.

*(Nota: Dentro del código de `cliente.py` hay una sección comentada al final que simula un error de falta de fondos para probar el manejo de errores y la restitución de el stock si el pedidio falla por alguna situacion).*

## Acceder a la Documentación (Swagger UI)

Una vez corriendo los servidores se puede acceder en un navegador para probar los endpoints gracias a swagger:

- **Pedidos (Orquestador):** http://localhost:8000/docs
- **Usuarios:** http://localhost:8001/docs
- **Inventario:** http://localhost:8002/docs
- **Pagos:** http://localhost:8003/docs
- **Preparación:** http://localhost:8004/docs
- **Notificaciones:** http://localhost:8005/docs