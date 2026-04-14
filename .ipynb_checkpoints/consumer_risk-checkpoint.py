from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'transactions',
    bootstrap_servers='broker:9092',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

for message in consumer:
    tx = message.value  

    print(tx)

    if tx.get('amount', 0) > 3000:
        tx['risk_level'] = "HIGH"
    elif tx.get('amount', 0) > 1000:
        tx['risk_level'] = "MEDIUM"
    else: 
        tx['risk_level'] = "LOW"

    print(tx)