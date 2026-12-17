import requests
import pytest


@pytest.fixture(scope='session', autouse=True)
def start_and_finish():
    print('Start testing')
    yield
    print('Testing completed')


@pytest.fixture(autouse=True)
def before_after_test():
    print('before test')
    yield
    print('after test')


@pytest.fixture()
def new_object_id():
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
    print('deleting the object')
    requests.delete(f'http://objapi.course.qa-practice.com/object/{object_id}')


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
    print('test')
    headers = {'Content-Type': 'application/json'}
    response = requests.post(
        'http://objapi.course.qa-practice.com/object',
        json=body,
        headers=headers
    )
    assert response.status_code in (200, 201)
    assert response.json()['name'] == body['name']
    assert response.json()['data'] == body['data']


@pytest.mark.medium
def test_get_one_object(new_object_id):
    print('test')
    response = requests.get(
        f'http://objapi.course.qa-practice.com/object/{new_object_id}'
    ).json()
    assert response['id'] == new_object_id


def test_get_all_objects():
    print('test')
    response = requests.get(
        'http://objapi.course.qa-practice.com/object'
    )
    assert response.status_code == 200, 'Status code is incorrect'
    objects = response.json()
    assert len(objects) > 0, 'No objects returned'


def test_put_object(new_object_id):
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
    assert response['name'] == 'First object-UPD'


def test_patch_object(new_object_id):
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
    assert response['name'] == 'First object-PATCH'


def test_delete_object(new_object_id):
    print('test')
    response = requests.delete(
        f'http://objapi.course.qa-practice.com/object/{new_object_id}'
    )
    assert response.status_code in (200, 204)
