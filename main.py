
from app.core.config import settings


def main()->None:
    print("Hello World: ", settings.azure_api_key)
    print("Bye bye")

if __name__ == "__main__":
    main()
