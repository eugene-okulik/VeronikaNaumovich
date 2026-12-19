import allure


class Endpoint:
    url = 'http://objapi.course.qa-practice.com/object'
    response = None
    json = None
    headers = {'Content-Type': 'application/json'}

    @allure.step('Check that status code is 200 or 201')
    def check_status_is_200_or_201(self):
        assert self.response.status_code in (200, 201)

    @allure.step('Check that status code is 200')
    def check_status_is_200(self):
        assert self.response.status_code == 200

    @allure.step('Check that status code is 200 or 204')
    def check_status_is_200_or_204(self):
        assert self.response.status_code in (200, 204)

    @allure.step('Check that response name is the same as sent')
    def check_name_is_correct(self, name):
        assert self.json['name'] == name

    @allure.step('Check that response data is the same as sent')
    def check_data_is_correct(self, data):
        assert self.json['data'] == data

    @allure.step('Check that response id is correct')
    def check_id_is_correct(self, object_id):
        assert self.json['id'] == object_id

    @allure.step('Check that objects list is not empty')
    def check_objects_list_not_empty(self):
        assert len(self.json) > 0
