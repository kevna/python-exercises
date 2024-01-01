from abc import ABC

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
    match play['type']:
        case 'tragedy':
            return TragedyCalculator(performance, play)
        case 'comedy':
            return ComedyCalculator(performance, play)
        case _:
            raise Exception(f'Unkown type {play["type"]}')


class PerformanceCalculator(ABC):
    def __init__(self, performance: dict, play: dict):
        self.performance = performance
        self.play = play

    @property
    def amount(self) -> int:
        raise NotImplementedError()

    @property
    def volume_credits(self) -> int:
        return max(self.performance['audience'] - 30, 0)


class TragedyCalculator(PerformanceCalculator):
    @property
    def amount(self) -> int:
        result = 40000
        if self.performance['audience'] > 30:
            result += 1000 * (self.performance['audience'] - 30)
        return result


class ComedyCalculator(PerformanceCalculator):
    @property
    def amount(self) -> int:
        result = 30000
        if self.performance['audience'] > 20:
            result += 10000 + 500 * (self.performance['audience'] - 20)
        result += 300 * self.performance['audience']
        return result

    @property
    def volume_credits(self) -> int:
        return super().volume_credits + (self.performance['audience'] // 5)
