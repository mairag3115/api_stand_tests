import configuration
import requests
import data

# Función para enviar la solicitud de creación de usuario (POST)
def post_new_user(body):
    return requests.post(configuration.URL_SERVICE + configuration.CREATE_USER_PATH,
                         json=body,
                         headers=data.headers)

# Función para obtener los datos de la tabla de usuarios (GET)
def get_users_table():
    return requests.get(configuration.URL_SERVICE + configuration.USERS_TABLE_PATH)