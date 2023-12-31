def statement(invoice: dict, plays: dict) -> str:
    def play_for(performance: dict) -> dict:
        return plays[performance['playID']]

    def amount_for(performance: dict) -> int:
        result = 0
        match play_for(performance)['type']:
            case 'tragedy':
                result = 40000
                if performance['audience'] > 30:
                    result += 1000 * (performance['audience'] - 30)
            case 'comedy':
                result = 30000
                if performance['audience'] > 20:
                    result += 10000 + 500 * (performance['audience'] - 20)
                result += 300 * performance['audience']
            case _:
                raise Exception(f'Unkown type {play_for(performance)["type"]}')
        return result

    total_amount = 0
    volume_credits = 0
    result = f'Statement for {invoice["customer"]}\n'
    for perf in invoice['performances']:
        volume_credits += max(perf['audience'] - 30, 0)
        if play_for(perf)['type'] == 'comedy':
            volume_credits += perf['audience'] // 5

        result += f'  {play_for(perf)["name"]}: {amount_for(perf)/100:.2f} ({perf["audience"]} seats)\n'
        total_amount += amount_for(perf)
    result += f'Amount owed is {total_amount/100:.2f}\n'
    result += f'You earned {volume_credits} credits\n'
    return result
