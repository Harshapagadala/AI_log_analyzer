
# ==========================================================
# PROJECT: AI LOG ANALYZER
# FILE: knowledge_retriever.py
#
# PURPOSE:
# Store historical incidents in ChromaDB and retrieve
# incidents similar to a new application error.
#
# CONCEPTS:
# 1. ChromaDB
# 2. Vector databases
# 3. Embeddings
# 4. Semantic search
# 5. File handling
# 6. Functions
# ==========================================================

from pathlib import Path
import chromadb


# STEP 1: Define project paths
# __file__ represents the location of this Python file.
# parent.parent takes us from src/ to the project root.

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Location of our historical incident text file
INCIDENT_FILE = PROJECT_ROOT / "knowledge_base" / "historical_incidents.txt"

# ChromaDB will persist its database in this folder
DATABASE_PATH = PROJECT_ROOT / "chroma_db"


# STEP 2: Create a persistent ChromaDB client
# PersistentClient saves our vector database locally.
client = chromadb.PersistentClient(path=str(DATABASE_PATH))


# STEP 3: Create or retrieve a collection
# A collection is similar to a table in a traditional database.
collection = client.get_or_create_collection(
    name="historical_incidents"
)


def load_historical_incidents():
    """
    PURPOSE:
    Read historical incidents from the text file.

    Each incident is separated using three hyphens.
    """

    # Read the complete incident file
    with open(INCIDENT_FILE, "r", encoding="utf-8") as file:
        content = file.read()

    # Split the file into individual incident documents
    incidents = content.split("---")

    # Remove unnecessary spaces and empty entries
    incidents = [
        incident.strip()
        for incident in incidents
        if incident.strip()
    ]

    return incidents


def store_incidents():
    """
    PURPOSE:
    Store historical incident descriptions in ChromaDB.

    ChromaDB automatically generates embeddings using
    its default embedding function.
    """

    incidents = load_historical_incidents()

    # Create unique IDs for each historical incident
    incident_ids = [
        f"INC{i:03d}"
        for i in range(1, len(incidents) + 1)
    ]

    # Upsert inserts new records or updates existing records.
    # This avoids duplicate records when we run the script again.
    collection.upsert(
        ids=incident_ids,
        documents=incidents
    )

    print(f"Stored {len(incidents)} historical incidents.")



def retrieve_similar_incidents(query, number_of_results=3):
    """
    PURPOSE:
    Retrieve historical incidents relevant to the current logs.

    DISTANCE:
    ChromaDB returns a distance score for each match.
    Lower distance means a closer match.

    FILTERING:
    Only return matches that pass our configured
    distance threshold. The threshold needs testing
    against our sample incidents.
    """

    # Search ChromaDB and request both documents and distances
    results = collection.query(
        query_texts=[query],
        n_results=number_of_results,
        include=["documents", "distances"]
    )

    # Retrieve matching documents and their distance scores
    documents = results["documents"][0]
    distances = results["distances"][0]

    # Keep only sufficiently similar incidents.
    # This is an initial threshold; we will tune it with tests.
    similarity_threshold = 1.0

    relevant_incidents = []

    for document, distance in zip(documents, distances):
        if distance <= similarity_threshold:
            relevant_incidents.append(document)

    return relevant_incidents


if __name__ == "__main__":
    store_incidents()

    search_query = "Application database connection timeout"

    print("\n========== HISTORICAL INCIDENT SEARCH ==========")

    matching_incidents = retrieve_similar_incidents(search_query)

    for index, incident in enumerate(matching_incidents, start=1):
        print(f"\nMatch {index}:")
        print(incident)
