# Make sure you have activated the venv
print('Sending events to Event Hub...')
from azure.eventhub import EventHubProducerClient, EventData
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
connection_str = os.getenv("EVENTHUB_CONNECTION_STR_SEND")
eventhub_name = os.getenv("EVENTHUB_NAME")

producer = EventHubProducerClient.from_connection_string(
    conn_str=connection_str, eventhub_name=eventhub_name
)

with producer:
    event_data_batch = producer.create_batch()
    event_data_batch.add(EventData("Hello KiranChilledOut from Python with Hub String!"))
    event_data_batch.add(EventData("Test log from Event Hub"))
    producer.send_batch(event_data_batch)

print("✅ Events successfully sent to Event Hub.")
