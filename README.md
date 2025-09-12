# Cajero Automático 💵
Este proyecto es una simulación de un cajero automático en **Python**, desarrollado como ejercicio del protocolo colaborativo **Estructuras de Datos**.

---

## 🚀 Funcionalidades

- 🔑 Validación de PIN (3 intentos antes de bloquear el acceso).  
- 💰 Consultar saldo disponible.  
- ➕ Depositar dinero (validando montos mayores a 0).  
- ➖ Retirar dinero (verificando saldo suficiente).  
- 📝 Mostrar historial de transacciones (depósitos y retiros).  
- ✅ Manejo de entradas inválidas para evitar errores.  
- 🎨 Presentación clara y amigable en consola.  

---

## 📊 Uso de Estructuras de Datos

🧩 Se aplican **listas de Python (list[])** como estructura principal.  

- Lista `historial` → almacena cada transacción realizada.  
- Uso de **bucles for** para recorrer y mostrar operaciones.  
- Uso de **condicionales** (`if/else`) para validar montos, saldo y opciones del menú.  
- Ejemplo de operación con lista:

```python
historial = []
historial.append("Depósito: +$100.00")
historial.append("Retiro: -$50.00")
```
👉 Aunque el proyecto principal usa listas unidimensionales, podría extenderse a estructuras más complejas (diccionarios o clases) para manejar múltiples cuentas o cajeros.

📂 Estructura del Proyecto
```
cajero-python/
├── cajero.py    # Código Python
└── README.md    # Documentación del proyecto
```
🛠️ Tecnologías

-Python Python 3.13.7

-Git y GitHub

-Visual Studio Code 


✒️ Autor

Alexis Juliette Cera Paez

Materia: Estructuras de Datos

Universidad de Cartagena / Profesor: Jhon Arrieta
