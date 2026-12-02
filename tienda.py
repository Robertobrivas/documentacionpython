def calcular_descuento(precio,porcentaje):
        if not 0 <=porcentaje <=100:
                raise ValueError("el porcentaje debe de estar entre 0 y 100")
        return precio*(1-porcentaje/100)

def calcular_total(precios, iva=21.0):
        return round(sum(precios)*(1+iva/100),2)