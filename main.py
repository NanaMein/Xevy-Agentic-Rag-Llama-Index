
from app.chroma_rag_app.ingest_data_sources import ask_query


def main()->None:
    print("Hello World:")
    resp = ask_query("what is nikke?")
    print(resp)
    print("Bye bye")

if __name__ == "__main__":
    main()
