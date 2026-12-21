from locust import task, HttpUser


class ObjectUser(HttpUser):
    def on_start(self):
        response = self.client.post(
            '/object',
            json={
                "name": "First object",
                "data": {
                    "color": "white",
                    "size": "big"
                }
            }
        )
        self.object_id = response.json()['id']

    @task(1)
    def get_all_objects(self):
        self.client.get('/object')

    @task(3)
    def get_one_object(self):
        self.client.get(f'/object/{self.object_id}')

    def on_stop(self):
        self.client.delete(f'/object/{self.object_id}')
