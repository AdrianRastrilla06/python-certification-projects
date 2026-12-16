# Budget App (App de Presupuesto)

Aplicación de consola desarrollada en Python para gestionar presupuestos por categorías, registrar ingresos y gastos, realizar transferencias entre fondos y visualizar la distribución porcentual del gasto mediante un gráfico de barras en texto.

Proyecto realizado como parte de la certificación de Python de **freeCodeCamp**.

## Características

- **Gestión de categorías (`Category`):** Permite crear distintas partidas presupuestarias (`Food`, `Clothing`, `Auto`, etc.) con su propio libro mayor (`ledger`).
- **Control de movimientos:** Métodos `deposit` y `withdraw` con validación automática de saldo disponible mediante `check_funds`.
- **Transferencias entre categorías:** Método `transfer` que registra la salida en la categoría de origen y el ingreso correspondiente en la de destino.
- **Formato de extracto:** Implementación de `__str__` para imprimir un recibo alineado de 30 caracteres de ancho con el desglose y el saldo total.
- **Gráfico de gastos (`create_spend_chart`):** Función que calcula el porcentaje de retiro de cada categoría respecto al gasto total (redondeado hacia abajo a decenas) y genera un gráfico ASCII vertical.

## Ejemplo de uso y salida

```python
from main import Category, create_spend_chart

food = Category('Food')
food.deposit(1000, 'initial deposit')
food.withdraw(10.15, 'groceries')
food.withdraw(15.89, 'restaurant and more food for dessert')

clothing = Category('Clothing')
food.transfer(50, clothing)

print(food)
print(create_spend_chart([food, clothing]))
```

Salida en consola:

```text
*************Food*************
initial deposit        1000.00
groceries               -10.15
restaurant and more foo -15.89
Transfer to Clothing    -50.00
Total: 923.96

Percentage spent by category
100|       
 90|       
 80|       
 70|       
 60|       
 50|       
 40|       
 30|       
 20|       
 10|       
  0| o  o  
    -------
     F  C  
     o  l  
     o  o  
     d  t  
        h  
        i  
        n  
        g  
```
