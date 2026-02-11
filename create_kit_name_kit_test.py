import data
import sender_stand_request

#obtener token
def get_new_user_token():
    user_body = data.user_body.copy()
    response = sender_stand_request.create_new_user(user_body)
    return response.json()["authToken"]

#modificar el nombre
def get_kit_body(name):
    current_body = data.kit_body.copy()
    current_body["name"] = name
    return current_body

#pruebas positivas
def positive_assert(name):
    kit_body = get_kit_body(name)
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(kit_body, auth_token)

    assert response.status_code == 201
    assert response.json()["name"] == name

#pruebas negativas
def negative_assert_code_400(name):
    kit_body = get_kit_body(name)
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(kit_body, auth_token)

    assert response.status_code == 400

#Creación del primer test
def test_create_kit_name_1_char():
    positive_assert("a")