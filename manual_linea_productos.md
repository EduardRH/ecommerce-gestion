# Manual de Línea de Productos de Software (SPL) - E-commerce

Este manual explica cómo se gestiona la variabilidad y reutilización en nuestro sistema de E-commerce desarrollado con Django.

## Patrón de Reutilización y Gestión de Variabilidad

En este proyecto se utiliza el patrón de **Enlace en Tiempo de Configuración (Configuration-time Binding)** a través de una arquitectura basada en componentes modulares independientes (Django Apps) y un archivo de configuración unificado (`config_product.py`).

1. **Separación de Variantes (Modularización)**:
   - **Core (Catálogo de productos)**: Es el núcleo del sistema, obligatorio para todos los productos de la línea de software. Se encapsula en la app `core`.
   - **Variante Opcional (Exportar reportes a PDF)**: Es una característica opcional del sistema, encapsulada de manera aislada en la app `reports`.

2. **Mecanismo de Selección (Configuración)**:
   - El archivo `ecommerce_project/config_product.py` actúa como la base de configuración de las características (features) de los productos de la línea (`PRODUCT_A` y `PRODUCT_B`).
   - `settings.py` importa la variante seleccionada (`ACTIVE_PRODUCT`) e integra esta configuración modificando la lista de aplicaciones instaladas (`INSTALLED_APPS`).
   - La vista (`views.py`) de la app core inyecta la bandera `ENABLE_REPORTS` en el contexto de la plantilla, permitiendo una renderización condicional (variabilidad a nivel de presentación).
   - Las rutas (`urls.py`) utilizan `include()` de forma condicional basándose en la configuración activa, impidiendo el registro de las rutas de la app de reportes si la característica está deshabilitada (variabilidad a nivel de control/ruteo).

---

## Modelo de Características (Feature Model)

El siguiente diagrama de árbol en formato texto ilustra las características obligatorias, opcionales y alternativas del sistema:

```text
[E-Commerce SPL] (Raíz)
   ├── [Obligatorio] Core_Catalog (Catálogo de productos)
   │      └── [Obligatorio] Ver_Productos (Visualización de lista de productos)
   └── [Opcional] Reports_Module (Módulo de exportación de reportes)
          └── [Obligatorio] Export_PDF (Generación de archivos PDF)
```

---

## Instrucciones para Cambiar de Variante de Producto

Para alternar entre el sistema básico (sin reportes) y el completo (con reportes):

1. Abra el archivo [config_product.py](file:///c:/Users/eduar/Desktop/ecommerce/ecommerce_project/config_product.py).
2. Modifique la línea final:
   ```python
   # Para activar el producto B (con reportes)
   ACTIVE_PRODUCT = PRODUCT_B
   
   # O cambie a PRODUCT_A para desactivar reportes (producto básico)
   ACTIVE_PRODUCT = PRODUCT_A
   ```
3. Ejecute las migraciones e inicie el servidor de Django:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   python manage.py runserver
   ```
