import requests


def post_a_object():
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
    assert response.status_code in (200, 201), 'Status code is incorrect'
    assert response.json()['name'] == 'First object', 'Name is incorrect'


def new_object():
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
    return response.json()['id']


def clear(object_id):
    requests.delete(f'http://objapi.course.qa-practice.com/object/{object_id}')


def get_all_objects():
    object_id = new_object()
    response = requests.get('http://objapi.course.qa-practice.com/object')
    assert response.status_code == 200, 'Status code is incorrect'
    objects = response.json()
    assert len(objects) > 0, 'No objects returned'
    clear(object_id)


def get_object_by_id():
    object_id = new_object()
    response = requests.get(f'http://objapi.course.qa-practice.com/object/{object_id}')
    assert response.status_code == 200, 'Status code is incorrect'
    assert response.json()['id'] == object_id, 'Id is incorrect'
    clear(object_id)


def put_a_object():
    object_id = new_object()
    body = {
        "name": "First object-UPD",
        "data": {
            "color": "black",
            "size": "small"
        }
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.put(
        f'http://objapi.course.qa-practice.com/object/{object_id}',
        json=body,
        headers=headers
    ).json()
    assert response['name'] == 'First object-UPD'
    clear(object_id)


def patch_a_object():
    object_id = new_object()
    body = {
        "name": "First object-PATCH"
    }
    headers = {'Content-Type': 'application/json'}
    response = requests.patch(
        f'http://objapi.course.qa-practice.com/object/{object_id}',
        json=body,
        headers=headers
    ).json()
    assert response['name'] == 'First object-PATCH'
    clear(object_id)


def delete_a_object():
    object_id = new_object()
    response = requests.delete(f'http://objapi.course.qa-practice.com/object/{object_id}')
    assert response.status_code in (200, 204), 'Status code is incorrect'


get_all_objects()
get_object_by_id()
post_a_object()
put_a_object()
patch_a_object()
delete_a_object()
