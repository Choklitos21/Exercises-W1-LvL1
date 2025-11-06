cost = 300

def is_valid():
    try:
        amount = int(input("Cuantos panes desea comprar?: "))
        if amount < 0:
            print("La cantidad no puede ser menor a 0, intente nuevamente")
            is_valid()
        elif amount > 20:
            print(f"Precio total: {amount * cost} con descuento del 20% queda en {amount*cost - ((amount*cost)*0.1)} ")
        elif amount > 50:
            print(f"Precio total: {amount * cost} con descuento del 20% queda en {amount*cost - ((amount*cost)*0.2)} ")
        else:
            print(f"Precio total: {amount * cost} sin descuento")
    except ValueError:
        print("Dato no valido, intente nuevamente")
        is_valid()

while True:
    is_valid()
    stop = input("Enter para terminar, cualquier dato para continuar: ")
    if not stop:
        break