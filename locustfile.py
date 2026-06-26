from locust import HttpUser, task, between
import random
import string


code_pool = []

def random_url():
    path = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"https://example.com/{path}"


class URLShortenerUser(HttpUser):
    wait_time = between(0.95, 1)

    @task(1)
    def create_short_url(self):
        payload = {
            "original_url": random_url()
        }

        with self.client.post("/urls/", json=payload, catch_response=True) as resp:
            if resp.status_code == 200 or resp.status_code == 201:
                data = resp.json()
                code = data.get("code")
                if code:
                    code_pool.append(code)
                resp.success()
            else:
                resp.failure(f"Failed create: {resp.status_code}")

    @task(10)
    def redirect_short_url(self):
        if not code_pool:
            return

        code = random.choice(code_pool)
        self.client.get(f"/{code}/", allow_redirects=False)
