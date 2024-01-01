import pytest

from refactoring.step03 import statement as statement03
from refactoring.step04 import statement as statement04
from refactoring.step05 import statement as statement05


BIGCO_INVOICE = {
    'customer': 'BigCo',
    'performances': [
        {'playID': 'hamlet', 'audience': 55},
        {'playID': 'as-like', 'audience': 35},
        {'playID': 'othello', 'audience': 40},
    ],
}
PLAYS = {
    'hamlet': {'name': 'Hamlet', 'type': 'tragedy'},
    'as-like': {'name': 'As You Like It', 'type': 'comedy'},
    'othello': {'name': 'Othello', 'type': 'tragedy'},
}


@pytest.mark.parametrize('invoice, plays, expected', (
    (
        BIGCO_INVOICE,
        PLAYS,
        {
            'customer': 'BigCo',
            'performances': [
                {
                    **BIGCO_INVOICE['performances'][0],
                    'play': PLAYS['hamlet'],
                    'amount': 65000,
                    'volume_credits': 25,
                },
                {
                    **BIGCO_INVOICE['performances'][1],
                    'play': PLAYS['as-like'],
                    'amount': 58000,
                    'volume_credits': 12,
                },
                {
                    **BIGCO_INVOICE['performances'][2],
                    'play': PLAYS['othello'],
                    'amount': 50000,
                    'volume_credits': 10,
                },
            ],
            'amount': 173000,
            'volume_credits': 47,
        },
    ),
))
@pytest.mark.parametrize('module', (statement03, statement04, statement05))
def test_create_statement_data(module, invoice, plays, expected):
    result = module.create_statement_data(invoice, plays)
    assert expected == result


@pytest.mark.parametrize('invoice, plays, expected', (
    (
        BIGCO_INVOICE,
        PLAYS,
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
@pytest.mark.parametrize('module', (statement03, statement04, statement05))
def test_statement(module, invoice, plays, expected):
    result = module.statement(invoice, plays)
    assert expected == result


@pytest.mark.parametrize('invoice, plays, expected', (
    (
        BIGCO_INVOICE,
        PLAYS,
        (
            '<h1>Statement for BigCo</h1>\n'
            '<table>\n'
            '<tr><th>play</th><th>seats</th><th>cost</th></tr>\n'
            '<tr><td>Hamlet</td><td>55</td><td>650.00</td></tr>\n'
            '<tr><td>As You Like It</td><td>35</td><td>580.00</td></tr>\n'
            '<tr><td>Othello</td><td>40</td><td>500.00</td></tr>\n'
            '</table>\n'
            '<p>Amount owed is 1730.00</p>\n'
            '<p>You earned 47 credits</p>\n'
        ),
    ),
))
@pytest.mark.parametrize('module', (statement03, statement04, statement05))
def test_statement_html(module, invoice, plays, expected):
    result = module.statement_html(invoice, plays)
    assert expected == result
