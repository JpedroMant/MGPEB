modulos = [
    {"id": 1, "name": "HAB","prioridade":1, "combustivel": 85, "massa": 12000, "criticidade": 5, "chegada": "08:00"},
    {"id": 2, "name": "ENE","prioridade":1, "combustivel": 90, "massa": 10000, "criticidade": 5, "chegada": "08:10" },
    {"id": 3, "name": "MED","prioridade":2, "combustivel": 70, "massa": 8000, "criticidade": 5, "chegada": "08:20"},
    {"id": 4, "name": "LOG","prioridade":3, "combustivel": 60, "massa": 15000, "criticidade": 4, "chegada": "08:30"},
    {"id": 5, "name": "LAB","prioridade":4, "combustivel": 75, "massa": 9000, "criticidade": 3, "chegada": "08:40"},
]
# fila (FIFO)- ORDEM DE CHEGADA

fila_pouso = modulos.copy()

#pilha (LIFO) - REGISTRO DE EVENTOS

pilha_eventos = []

#BUSCAS

def buscar_menor_combustivel(lista):
    menor = lista[0]
    for m in lista:
        if m["combustivel"] < menor["combustivel"]:
            menor = m

    return menor

def buscar_maior_prioridade(lista):
    maior = lista[0]
    for m in lista:
        if m ["prioridade"] < maior["prioridade"]:
            maior = m
    return maior

def buscar_por_tipo(lista, tipo):
    resultado = []
    for m in lista:
        if m["name"] == tipo:
            resultado.append(m)
    return resultado

#BUBBLE SORT

def ordenar_por_prioridade(lista):
    n = len(lista)
    for i in range(n):
        for j in range(0, n - i - 1):
            if lista[j]["prioridade"] > lista[j + 1]["prioridade"]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]


#LÓGICA

def autorizar_pouso(modulo, atmosfera_ok, area_ok, sensores_ok):

    C = modulo["combustivel"] >= 30
    A = atmosfera_ok
    P = area_ok
    S = sensores_ok
    R = modulo["criticidade"] >= 5

    if (C and A and P and S) or (R and C and S):
        return True

    else:
        return False

#SIMULAÇÃO

def simular_pousos(fila):

    ordenar_por_prioridade(fila)

    print("\n === INÍCIO DA SIMULAÇÃO ===\n")

    for modulo in fila:
        atmosfera_ok = True
        area_ok = True
        sensores_ok = True

        autorizado = autorizar_pouso(modulo, atmosfera_ok, area_ok, sensores_ok)

        if autorizado:
            print(f"Módulo: {modulo['name']} (ID: {modulo['id']}) - MÓDULO AUTORIZADO PARA POUSO")
            pilha_eventos.append(f"{modulo['name']} pousou")
        else:
            print(f"Módulo: {modulo['name']} (ID: {modulo['id']}) - POUSO NEGADO")
            pilha_eventos.append(f"{modulo['name']} negado")

menor = buscar_menor_combustivel(fila_pouso)
print("menor combustível:", menor["name"], "-", menor["combustivel"], "%")

prioritario = buscar_maior_prioridade(modulos)
print("Maior prioridade", prioritario["name"])

medicos = buscar_por_tipo(modulos, "MED")
print("Módulos médicos encontrados:", len(medicos))

simular_pousos(fila_pouso)

print("\n=== REGISTRO DE EVENTOS ===\n")
while pilha_eventos:
    print(pilha_eventos.pop())