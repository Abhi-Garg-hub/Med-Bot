import os
from pinecone import Pinecone

PINECONE_API_KEY = os.environ.get("PINECONE_API_KEY", "")  # Replace with your actual API key

pc = Pinecone(api_key=PINECONE_API_KEY)
print(pc.list_indexes())  # List existing indexes
