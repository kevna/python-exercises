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

    def volume_credits_for(performance: dict) -> int:
        result = max(performance['audience'] - 30, 0)
        if play_for(performance)['type'] == 'comedy':
            result += performance['audience'] // 5
        return result

    def total_amount() -> int:
        return sum(amount_for(perf) for perf in invoice['performances'])

    def total_volume_credits() -> int:
        return sum(volume_credits_for(perf) for perf in invoice['performances'])

    def usd(amount: int) -> str:
        return f'{amount/100:.2f}'

    result = f'Statement for {invoice["customer"]}\n'
    for perf in invoice['performances']:
        result += f'  {play_for(perf)["name"]}: {usd(amount_for(perf))} ({perf["audience"]} seats)\n'
    result += f'Amount owed is {usd(total_amount())}\n'
    result += f'You earned {total_volume_credits()} credits\n'
    return result
