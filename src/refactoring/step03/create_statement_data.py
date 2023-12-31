def create_statement_data(invoice: dict, plays: dict):
    def play_for(performance: dict) -> dict:
        return plays[performance['playID']]

    def amount_for(performance: dict) -> int:
        result = 0
        match performance['play']['type']:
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
                raise Exception(f'Unkown type {performance["play"]["type"]}')
        return result

    def volume_credits_for(performance: dict) -> int:
        result = max(performance['audience'] - 30, 0)
        if performance['play']['type'] == 'comedy':
            result += performance['audience'] // 5
        return result

    def enrich_performance(performance: dict):
        result = {
            **performance,
            'play': play_for(performance)
        }
        result['amount'] = amount_for(result)
        result['volume_credits'] = volume_credits_for(result)
        return result

    def total_amount() -> int:
        return sum(perf['amount'] for perf in result['performances'])

    def total_volume_credits() -> int:
        return sum(perf['volume_credits'] for perf in result['performances'])

    result = {
        'customer': invoice['customer'],
        'performances': [enrich_performance(perf) for perf in invoice['performances']]
    }
    result['amount'] = total_amount()
    result['volume_credits'] = total_volume_credits()
    return result
