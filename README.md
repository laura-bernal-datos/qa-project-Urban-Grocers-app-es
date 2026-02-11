# Proyecto Urban Grocers 
## API Testing

## 📌 Descripción

Este proyecto contiene pruebas automatizadas para la API de Urban Grocers.

El objetivo es validar la creación de un kit para un usuario específico, verificando diferentes escenarios del campo "name".

Se utilizan pruebas positivas y negativas según la lista de comprobación.

---

## 🧪 Casos probados

Se validan los siguientes escenarios:

1. 1 carácter permitido
2. 511 caracteres permitidos
3. 0 caracteres (error esperado 400)
4. 512 caracteres (error esperado 400)
5. Caracteres especiales
6. Espacios
7. Números
8. Parámetro ausente
9. Tipo de dato incorrecto

---

## 🛠 Tecnologías utilizadas

- Python 3.12.10
- Pytest
- Requests

---

## 📂 Estructura del proyecto

- configuration.py → URL y endpoints
- data.py → Datos de prueba
- sender_stand_request.py → Funciones para enviar solicitudes
- create_kit_name_kit_test.py → Pruebas automatizadas
- README.md → Documentación
- .gitignore → Archivos ignorados

---

## ▶ Cómo ejecutar las pruebas

1. Instalar dependencias:

```
pip install requests pytest
```

2. Ejecutar desde la raíz del proyecto:

```
python -m pytest
```

---

## ⚠ Notas

Según las indicaciones algunas pruebas negativas pueden fallar si el servidor no valida correctamente las restricciones del campo "name".