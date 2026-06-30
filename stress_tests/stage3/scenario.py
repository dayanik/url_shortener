from locust import HttpUser, task, between
import random
import string


code_pool = []


def random_url():
    '''
    Возвращает url со случайно подобранным эндпоинтом длинной в 10 символов,
    состоящее из строчных букв английского алфавита и цифр.
    '''
    path = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"https://example.com/{path}"


class URLShortenerUser(HttpUser):
    host = 'http://45.150.38.151'
    wait_time = between(1, 3)

    @task(1)
    def create_short_url(self):
        '''
        Задача -- создание короткой ссылки.
        Отправляется POST запрос со сгенерированной url,
        в случае с удачным ответом полученная коротка ссылка сохраняется
        в списке code_url и отмечается запрос успешным,
        а в случае неудачного ответа -- пометка о неудаче.
        '''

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

    @task(9)
    def redirect_short_url(self):
        if not code_pool:
            return

        code = random.choice(code_pool)
        self.client.get(f"/{code}/", allow_redirects=False, name='/urls/')

    #@task
    def get_nginx(self):
        self.client.get('')
