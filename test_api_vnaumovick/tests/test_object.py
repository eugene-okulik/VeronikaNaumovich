import pytest

TEST_DATA = [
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


@pytest.mark.parametrize('data', TEST_DATA)
def test_post_object(create_object_endpoint, delete_object_endpoint, data):
    create_object_endpoint.create_new_object(payload=data)
    create_object_endpoint.check_status_is_200_or_201()
    create_object_endpoint.check_name_is_correct(data['name'])
    create_object_endpoint.check_data_is_correct(data['data'])
    delete_object_endpoint.delete_object(create_object_endpoint.object_id)
    delete_object_endpoint.check_status_is_200_or_204()


def test_get_one_object(get_object_endpoint, object_id):
    get_object_endpoint.get_one_object(object_id)
    get_object_endpoint.check_status_is_200()
    get_object_endpoint.check_id_is_correct(object_id)


def test_get_all_objects(get_all_objects_endpoint, object_id):
    get_all_objects_endpoint.get_all_objects()
    get_all_objects_endpoint.check_status_is_200()
    get_all_objects_endpoint.check_objects_list_not_empty()


def test_put_object(put_object_endpoint, object_id):
    payload = {
        "name": "First object-UPD",
        "data": {
            "color": "black",
            "size": "small"
        }
    }
    put_object_endpoint.put_object(object_id, payload)
    put_object_endpoint.check_status_is_200()
    put_object_endpoint.check_name_is_correct(payload['name'])


def test_patch_object(patch_object_endpoint, object_id):
    payload = {
        "name": "First object-PATCH"
    }
    patch_object_endpoint.patch_object(object_id, payload)
    patch_object_endpoint.check_status_is_200()
    patch_object_endpoint.check_name_is_correct(payload['name'])


def test_delete_object(delete_object_endpoint, object_id):
    delete_object_endpoint.delete_object(object_id)
    delete_object_endpoint.check_status_is_200_or_204()
