#Practica integradora Python y SQL
#Gestion de productos y ventas de tecnologia

nombre_producto = "Notebook Lenovo"
precio_producto = 259200.5
stock = 12
descuento = True

#mostrar resumen de producto
print(f"Nombre: {nombre_producto} - Precio: {precio_producto} - Stock: {stock} - Descuento: {descuento}")

print(f"Nombre: {nombre_producto}")
print(f"Nombre: {precio_producto}")
print(f"Nombre: {stock}")
print(f"Nombre: {descuento}")

tipo_dato = type(nombre_producto)
print(tipo_dato)

precios = [122000,15000,18000]

for precio in precios:
    if precio >= 50000:
        print(f"{precio} caro") 
    else:
        print(f"{precio} barato")

almacen = {
    "Notebook": 10,
    "Mouse": 25,
    "Teclado": 15
}

almacen["Monitor"] = 8

stock_mouse = almacen["Mouse"]

print(almacen)
print(stock_mouse)


def resumen_estadistico(numeros):
    suma = sum(numeros)
    cantidad = len(numeros)
    promedio = suma / cantidad

    return suma,promedio,cantidad

suma,promedio,cantidad = resumen_estadistico(precios)

print(f"Suma: {suma} - Promedio: {promedio} - Cantidad: {cantidad}")

import sqlite3

conexion = sqlite3.connect("ventas.db")

cursor = conexion.cursor()

cursor.execute("""
Create table if not existS ventas_tecnologia(
    id INTEGER PRIMARY KEY,
    producto TEXT NOT NULL,
    categoria TEXT,
    pais TEXT NOT NULL,
    precio_unitario REAL NOT NULL,
    cantidad INTEGER NOT NULL
)
""")