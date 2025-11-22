from queue import Queue
from dataclasses import dataclass
import time
import random

@dataclass
class Request:
    id: int
    data: str


def generate_request(id: int, q: Queue):
    id += 1
    data = f'Milka номер {id}'
    req = Request(id,data)
    print(f'Відправляєм шоколадку {id} звірятку!')
    q.put(req)
    return id

def process_request(q: Queue):
    while not q.empty():
        cur_element = q.get()
        print(f'Маленьке звірятко загортає {cur_element.id}-й шоколад у фольгу.')
        time.sleep(random.uniform(0.5,1.5))
    print('Всі шоколадки загорнуті!')

def main():

    custom_id = 0
    q = Queue()
    try:
        while True:
            for _ in range(3):
                custom_id = generate_request(custom_id,q)
            process_request(q)
    except KeyboardInterrupt:
        print('Done.')


if __name__ == '__main__':
    main()
