"""
FocusForge — Load Testing — Performance (Locust)
Simulates concurrent users hitting FocusForge frontend assets and endpoints.
"""
from locust import HttpUser, task, between


class FocusForgeUser(HttpUser):
    wait_time = between(0.1, 0.5)

    @task(4)
    def load_index(self):
        self.client.get("/", name="GET / (index.html)")

    @task(2)
    def load_styles(self):
        self.client.get("/styles.css", name="GET /styles.css")

    @task(2)
    def load_app_js(self):
        self.client.get("/app.js", name="GET /app.js")

    @task(1)
    def load_manifest(self):
        self.client.get("/manifest.json", name="GET /manifest.json")

    @task(1)
    def load_sw(self):
        self.client.get("/sw.js", name="GET /sw.js")
