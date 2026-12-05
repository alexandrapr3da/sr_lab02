import random
import time
import pandas as pd
from recombee_api_client.api_client import RecombeeClient, Region
from recombee_api_client.api_requests import AddDetailView, Batch, RecommendItemsToUser
from recombee_api_client.exceptions import APIException

DB_NAME = 'alexandrapr3da-prod'
PRIVATE_TOKEN = 'CGHpFcc5emDfdJtWZTCcA5LIIeYthMtzTgK1SnqXoBjGv8OM7CMS4GeCcRpikT3H'
REGION = Region.EU_WEST

client = RecombeeClient(DB_NAME, PRIVATE_TOKEN, region=REGION)

PATH_DATASET = 'books.csv'


def generate_and_send_interactions():
    df = pd.read_csv(PATH_DATASET)
    df = df.dropna(subset=['isbn13', 'title']).copy()
    df['isbn13'] = df['isbn13'].astype(str)
    valid_item_ids = df['isbn13'].tolist()

    requests = []

    users = [f"user_{i:03d}" for i in range(1, 21)]
    for user_id in users:
        sampled_items = random.sample(valid_item_ids, 6)
        for item_id in sampled_items:
            requests.append(
                AddDetailView(user_id, item_id, cascade_create=True)
            )

    demo_user_id = "demo_user"
    demo_books = df[df['title'].str.contains('Harry Potter|Hobbit|Lord of the Rings', case=False, na=False)].head(4)
    if len(demo_books) < 3:
        demo_books = df.head(4)

    print(f"Istoric vizualizari create pentru '{demo_user_id}':")
    for _, row in demo_books.iterrows():
        print(f"  - [{row['isbn13']}] {row['title']} ({row['authors']})")
        requests.append(
            AddDetailView(demo_user_id, str(row['isbn13']), cascade_create=True)
        )

    print(f"\nSe trimit {len(requests)} interactiuni AddDetailView catre Recombee...")
    for i in range(0, len(requests), 100):
        batch_chunk = requests[i:i + 100]
        client.send(Batch(batch_chunk))
        print(f"  -> Lot trimis ({len(batch_chunk)} interactiuni)")

    print("Toate interactiunile au fost inregistrate cu succes!\n")
    return demo_user_id


def get_recommendations(user_id, count=5):
    print(f"Se solicita top {count} recomandari pentru '{user_id}'...")
    time.sleep(1)

    try:
        response = client.send(
            RecommendItemsToUser(user_id, count, return_properties=True)
        )
        print(f"\nRecomandari obtinute pentru '{user_id}':")
        print("-" * 60)
        for idx, item in enumerate(response['recomms'], start=1):
            vals = item.get('values', {})
            title = vals.get('title', 'N/A')
            authors = vals.get('authors', 'N/A')
            categories = vals.get('categories', 'N/A')
            rating = vals.get('average_rating', 'N/A')
            print(f"{idx}. {title} - {authors}")
            print(f"   ID: {item['id']} | Categorie: {categories} | Rating: {rating}")
        print("-" * 60)
    except APIException as e:
        print(f"Eroare la obtinerea recomandarilor: {e}")


if __name__ == "__main__":
    demo_id = generate_and_send_interactions()
    get_recommendations(demo_id, count=5)