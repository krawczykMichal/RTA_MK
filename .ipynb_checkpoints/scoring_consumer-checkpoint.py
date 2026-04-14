from kafka import KafkaConsumer, KafkaProducer
import json
from transaction_score import score_transaction

consumer = KafkaConsumer(
    'transactions',
    bootstrap_servers='broker:9092',
    auto_offset_reset='earliest',
    group_id='scoring-group',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

alert_producer = KafkaProducer(
    bootstrap_servers='broker:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)
for message in consumer:
    tx = message.value

    print("DEBUG:", tx)
    
for message in consumer:
    tx = message.value

    score, rules = score_transaction(tx)

    tx['score'] = score
    tx['rules'] = rules

    if score >= 3:
        print(f" ALERT: {tx['tx_id']} | score={score} | rules={rules}")

        alert_producer.send('alerts', tx)