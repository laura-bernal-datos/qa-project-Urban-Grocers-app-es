import data
import sender_stand_request


def get_new_user_token():
    response = sender_stand_request.create_new_user(data.user_body)
    return response.json()["authToken"]


def get_kit_body(name):
    current_body = data.kit_body.copy()
    current_body["name"] = name
    return current_body


def positive_assert(name):
    token = get_new_user_token()
    kit_body = get_kit_body(name)
    response = sender_stand_request.post_new_client_kit(kit_body, token)

    assert response.status_code == 201
    assert response.json()["name"] == name


def negative_assert_code_400(name):
    token = get_new_user_token()
    kit_body = get_kit_body(name)
    response = sender_stand_request.post_new_client_kit(kit_body, token)

    assert response.status_code == 400

    def test_create_kit_name_1_char():
        positive_assert("a")