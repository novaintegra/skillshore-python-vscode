# Lección 5: conjuntos (sin repetidos y sin orden)
tags = ["python", "sql", "python", "ai", "sql"]
unique = set(tags)
print(unique, len(unique))            # los repetidos desaparecen

ana = {"python", "sql", "excel"}
luis = {"python", "ai", "docker"}

print(ana | luis)    # unión: todo
print(ana & luis)    # intersección: lo común
print(ana - luis)    # diferencia: solo de Ana
print(ana ^ luis)    # diferencia simétrica: lo que no comparten

unique.add("docker")
unique.discard("sql")
print("ai" in unique, {"python"} <= ana)   # pertenencia y subconjunto

# Uso real: ¿qué habilidades le faltan a un candidato para un cargo?
required = {"python", "sql", "docker", "git"}
candidate = {"python", "git", "excel"}
print("Le faltan:", sorted(required - candidate))
