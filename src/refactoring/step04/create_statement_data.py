def create_statement_data(invoice: dict, plays: dict):
    def play_for(performance: dict) -> dict:
        return plays[performance['playID']]

    def enrich_performance(performance: dict):
        calculator = performance_calculator_factory(performance, play_for(performance))
        result = {
            **performance,
            'play': calculator.play,
            'amount': calculator.amount,
            'volume_credits': calculator.volume_credits,
        }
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


def performance_calculator_factory(performance: dict, play: dict) -> 'PerformanceCalculator':
    return PerformanceCalculator(performance, play)


class PerformanceCalculator:
    def __init__(self, performance: dict, play: dict):
        self.performance = performance
        self.play = play

    @property
    def amount(self) -> int:
        result = 0
        match self.play['type']:
            case 'tragedy':
                result = 40000
                if self.performance['audience'] > 30:
                    result += 1000 * (self.performance['audience'] - 30)
            case 'comedy':
                result = 30000
                if self.performance['audience'] > 20:
                    result += 10000 + 500 * (self.performance['audience'] - 20)
                result += 300 * self.performance['audience']
            case _:
                raise Exception(f'Unkown type {self.play["type"]}')
        return result

    @property
    def volume_credits(self) -> int:
        result = max(self.performance['audience'] - 30, 0)
        if self.play['type'] == 'comedy':
            result += self.performance['audience'] // 5
        return result
