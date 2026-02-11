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

#Test 2: 511 caracteres
def test_create_kit_name_511_chars():
    positive_assert("AbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabC")

#Test 3: El número de caracteres es menor que la cantidad permitida (0):
def test_create_kit_name_0_chars():
    negative_assert_code_400("")

#Test 4: El número de caracteres es mayor que la cantidad permitida (512):
def test_create_kit_name_512_chars():
    negative_assert_code_400("AbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdAbcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcdabcD")

#Test 5: Se permiten caracteres especiales:
def test_create_kit_name_special_chars():
    positive_assert("\"№%@\",")

#Test  6: Se permiten espacios:
def test_create_kit_name_with_spaces():
    positive_assert(" A Aaa ")

#Test 7: Se permiten números:
def test_create_kit_name_numbers():
    positive_assert("123")

#Test 8: El parámetro no se pasa en la solicitud:
def test_create_kit_name_no_name_parameter():
    negative_assert_code_400(None)

#Test 9: Se ha pasado un tipo de parámetro diferente (número):
def test_create_kit_name_number_type():
    negative_assert_code_400(123)
