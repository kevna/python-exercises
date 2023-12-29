import pytest

from refactoring.statement00 import statement


@pytest.mark.parametrize('invoice, plays, expected', (
    (
        {
            'customer': 'BigCo',
            'performances': [
                {'playID': 'hamlet', 'audience': 55},
                {'playID': 'as-like', 'audience': 35},
                {'playID': 'othello', 'audience': 40},
            ],
        },
        {
            'hamlet': {'name': 'Hamlet', 'type': 'tragedy'},
            'as-like': {'name': 'As You Like It', 'type': 'comedy'},
            'othello': {'name': 'Othello', 'type': 'tragedy'},
        },
        (
            'Statement for BigCo\n'
            '  Hamlet: 650.00 (55 seats)\n'
            '  As You Like It: 580.00 (35 seats)\n'
            '  Othello: 500.00 (40 seats)\n'
            'Amount owed is 1730.00\n'
            'You earned 47 credits\n'
        ),
    ),
))
def test_statement(invoice, plays, expected):
    result = statement(invoice, plays)
    assert expected == result
