# Make sure you have activated the venv
print('Receiving events from Event Hub...')
from azure.eventhub import EventHubConsumerClient

from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
connection_str = os.getenv("EVENTHUB_CONNECTION_STR_RECEIVE")
eventhub_name = os.getenv("EVENTHUB_NAME")
consumer_group = os.getenv("EVENTHUB_CONSUMER_GROUP")

def on_event(partition_context, event):
    # Print the received message
    print(f"📩 Received event: {event.body_as_str()} from partition {partition_context.partition_id}")
    # Update checkpoint so you don't read it again next time
    partition_context.update_checkpoint(event)

client = EventHubConsumerClient.from_connection_string(
    conn_str=connection_str,
    consumer_group=consumer_group,
    eventhub_name=eventhub_name
)

print("🔭 Listening for events... Press CTRL+C to stop.")
with client:
    client.receive(on_event=on_event, starting_position="-1")  # "-1" = read from beginning of stream
