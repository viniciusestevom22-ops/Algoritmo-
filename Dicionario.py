academico1 = {"nome": "Ana", "idade": 20, "curso": "Sistemas da Informação"}
academico2 = {"nome": "Maria", "idade": 22, "curso": "Engenharia de Software"}

print("Dicionário original:", academico1)
print("Nome de academico1: " + academico1["nome"])
print("Curso de academico2: " + academico2["curso"])

# Consulta
print("get():", academico1.get("nome"))
print("keys():", academico1.keys())
print("values():", academico1.values())
print("items():", academico1.items())

# Atualização
academico1.update({"idade": 21, "semestre": 3})
print("update():", academico1)

# setdefault
academico1.setdefault("turno", "Noturno")
print("setdefault():", academico1)

# pop (remove pela chave)
academico1.pop("semestre")
print("pop():", academico1)

# popitem (remove o último par inserido)
academico1.popitem()
print("popitem():", academico1)

# copy
novo_academico = academico1.copy()
print("copy():", novo_academico)

# fromkeys
novo_dicionario = dict.fromkeys(["nome", "idade", "curso"], "Não informado")
print("fromkeys():", novo_dicionario)

print("\nNome de academico1:", academico1["nome"])
print("Curso de academico2:", academico2["curso"])