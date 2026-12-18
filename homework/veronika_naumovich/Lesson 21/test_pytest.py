import requests
import pytest
import allure


@pytest.fixture(scope='session', autouse=True)
def start_and_finish():
    with allure.step("Start testing session"):
        print('Start testing')
    yield
    with allure.step("End testing session"):
        print('Testing completed')


@pytest.fixture(autouse=True)
def before_after_test():
    with allure.step("Before test"):
        print('before test')
    yield
    with allure.step("After test"):
        print('after test')


@pytest.fixture()
def new_object_id():
    with allure.step("Create test object"):
        body = {
            "name": "First object",
            "data": {
                "color": "white",
                "size": "big"
            }
        }
        headers = {'Content-Type': 'application/json'}
        response = requests.post(
            'http://objapi.course.qa-practice.com/object',
            json=body,
            headers=headers
        )
        object_id = response.json()['id']
        print(object_id)
    yield object_id
    with allure.step("Remove test object"):
        print('deleting the object')
        requests.delete(f'http://objapi.course.qa-practice.com/object/{object_id}')


@allure.feature("Object API")
@allure.story("Create object")
@allure.title("Создание объекта с параметрами: {body}")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.critical
@pytest.mark.parametrize(
    'body',
    [
        {
            "name": "First object",
            "data": {"color": "white", "size": "big"}
        },
        {
            "name": "Second object",
            "data": {"color": "black", "size": "small"}
        },
        {
            "name": "Third object",
            "data": {"color": "red", "size": "medium"}
        }
    ]
)
def test_post_object(body):
    with allure.step("Отправка POST-запроса на создание объекта"):
        print('test')
        headers = {'Content-Type': 'application/json'}
        response = requests.post(
            'http://objapi.course.qa-practice.com/object',
            json=body,
            headers=headers
        )
    with allure.step("Проверка статус-кода и тела ответа"):
        assert response.status_code in (200, 201)
        assert response.json()['name'] == body['name']
        assert response.json()['data'] == body['data']


@allure.feature("Object API")
@allure.story("Get object")
@allure.title("Получение объекта по ID")
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.medium
def test_get_one_object(new_object_id):
    with allure.step(f"GET-запрос объекта с ID: {new_object_id}"):
        print('test')
        response = requests.get(
            f'http://objapi.course.qa-practice.com/object/{new_object_id}'
        ).json()
    with allure.step("Проверка совпадения ID"):
        assert response['id'] == new_object_id


@allure.feature("Object API")
@allure.story("Get all objects")
@allure.title("Получение списка всех объектов")
@allure.severity(allure.severity_level.NORMAL)
def test_get_all_objects():
    with allure.step("GET-запрос списка всех объектов"):
        print('test')
        response = requests.get(
            'http://objapi.course.qa-practice.com/object'
        )
    with allure.step("Проверка статус-кода и наличия объектов"):
        assert response.status_code == 200, 'Status code is incorrect'
        objects = response.json()
        assert len(objects) > 0, 'No objects returned'


@allure.feature("Object API")
@allure.story("Update object(PUT)")
@allure.title("Полное обновление объекта")
@allure.severity(allure.severity_level.NORMAL)
def test_put_object(new_object_id):
    with allure.step("Подготовка тела запроса и отправка PUT"):
        print('test')
        body = {
            "name": "First object-UPD",
            "data": {
                "color": "black",
                "size": "small"
            }
        }
        headers = {'Content-Type': 'application/json'}
        response = requests.put(
            f'http://objapi.course.qa-practice.com/object/{new_object_id}',
            json=body,
            headers=headers
        ).json()
    with allure.step("Проверка обновленного имени объекта"):
        assert response['name'] == 'First object-UPD'


@allure.feature("Object API")
@allure.story("Update object(PATCH)")
@allure.title("Частичное обновление объекта")
@allure.severity(allure.severity_level.NORMAL)
def test_patch_object(new_object_id):
    with allure.step("Подготовка тела запроса и отправка PATCH"):
        print('test')
        body = {
            "name": "First object-PATCH"
        }
        headers = {'Content-Type': 'application/json'}
        response = requests.patch(
            f'http://objapi.course.qa-practice.com/object/{new_object_id}',
            json=body,
            headers=headers
        ).json()
    with allure.step("Проверка нового имени объекта"):
        assert response['name'] == 'First object-PATCH'


@allure.feature("Object API")
@allure.story("Delete object")
@allure.title("Удаление объекта")
@allure.severity(allure.severity_level.NORMAL)
def test_delete_object(new_object_id):
    with allure.step(f"Отправка DELETE-запроса для ID: {new_object_id}"):
        print('test')
        response = requests.delete(
            f'http://objapi.course.qa-practice.com/object/{new_object_id}'
        )
    with allure.step("Проверка статус-кода удаления"):
        assert response.status_code in (200, 204)
