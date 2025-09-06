from locust import HttpUser, task, between

class ItemUser(HttpUser):
    wait_time = between(1, 2)

    @task
    def get_item(self):
        # adjust the endpoint if yours is different
        self.client.get("/items/1")
