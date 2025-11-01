#Declaramos una lista de los usuarios.

users = [
    {"id": 1, "email": "ana@example.com",   "is_active": True,  "roles": ["admin", "editor"]},
    {"id": 2, "email": "borja@example.com", "is_active": False, "roles": ["viewer"]},
    {"id": 3, "email": "carla@example.com", "is_active": True,  "roles": ["editor", "viewer"]},
    {"id": 4, "email": "david@example.com", "is_active": True,  "roles": ["viewer"]},
    {"id": 5, "email": "eva@example.com",   "is_active": True,  "roles": ["editor", "editor"]}
]

def SeeIfActive(users):

    #Comprovamos si estan activos
    return sorted(x["email"] for x in users if x["is_active"])


def unique_rols(users):
    rols = []
    for user in users:
        rols.extend(user["roles"])
    return set(rols)

print(unique_rols(users))
print(SeeIfActive(users))
