# Configuration of variability for the Software Product Line (SPL)

# Product A: Basic E-commerce system without reports
PRODUCT_A = {
    'NAME': 'E-commerce Básico (Producto A)',
    'ENABLE_REPORTS': False,
}

# Product B: Complete E-commerce system with reports
PRODUCT_B = {
    'NAME': 'E-commerce Completo (Producto B)',
    'ENABLE_REPORTS': True,
}

# Selection of the active product variant
# Change this to PRODUCT_A or PRODUCT_B to toggle the features of the system
ACTIVE_PRODUCT = PRODUCT_B
