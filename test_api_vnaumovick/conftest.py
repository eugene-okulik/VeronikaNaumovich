import pytest

from endpoints.create_object import CreateObject
from endpoints.get_object import GetObject, GetAllObjects
from endpoints.put_object import PutObject
from endpoints.patch_object import PatchObject
from endpoints.delete_object import DeleteObject


@pytest.fixture()
def create_object_endpoint():
    return CreateObject()


@pytest.fixture()
def get_object_endpoint():
    return GetObject()


@pytest.fixture()
def get_all_objects_endpoint():
    return GetAllObjects()


@pytest.fixture()
def put_object_endpoint():
    return PutObject()


@pytest.fixture()
def patch_object_endpoint():
    return PatchObject()


@pytest.fixture()
def delete_object_endpoint():
    return DeleteObject()


@pytest.fixture()
def object_id(create_object_endpoint, delete_object_endpoint):
    payload = {
        "name": "Generic object",
        "data": {
            "color": "white",
            "size": "big"
        }
    }
    create_object_endpoint.create_new_object(payload)
    yield create_object_endpoint.object_id
    delete_object_endpoint.delete_object(create_object_endpoint.object_id)
