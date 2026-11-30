import requests
import os
from dotenv import load_dotenv

def load_secrets():
    load_dotenv()

def get_wx():
    url = os.getenv('WX_URL')
    email = os.getenv('EMAIL')

    headers = {
        'User-Agent': url,
        'Email': email
    }

    response = requests.get(url, headers=headers)
    print(response.text)

def main():
    load_secrets()
    get_wx()

if __name__ == '__main__':
    main()
