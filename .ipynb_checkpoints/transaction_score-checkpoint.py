from datetime import datetime
def score_transaction(tx):
    score = 0
    rules = []

    hour = tx.get('hour')
    if hour is None and tx.get('timestamp'):
        hour = datetime.fromisoformat(tx['timestamp']).hour
    if tx.get('amount', 0) > 3000:
        score +=3
        rules.append("R1")
    if tx.get('amount',0) > 1500 and tx.get('category') == 'elektronika':
        score +=2
        rules.append("R2")
    if hour is not None and hour < 6:
        score +=1
        rules.append("R3")
         
    return score, rules

# Test
test_tx = {'tx_id': 'TX999', 'amount': 4500.0, 'category': 'elektronika',
           'timestamp': '2026-04-01T03:15:00'}
print(score_transaction(test_tx))  # powinno dać score >= 5