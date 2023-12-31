from .create_statement_data import create_statement_data

def usd(amount: int) -> str:
    return f'{amount/100:.2f}'


def statement(invoice: dict, plays: dict) -> str:
    return render_plain_text(create_statement_data(invoice, plays))


def render_plain_text(data: dict) -> str:
    result = f'Statement for {data["customer"]}\n'
    for perf in data['performances']:
        result += f'  {perf["play"]["name"]}: {usd(perf["amount"])} ({perf["audience"]} seats)\n'
    result += f'Amount owed is {usd(data["amount"])}\n'
    result += f'You earned {data["volume_credits"]} credits\n'
    return result


def statement_html(invoice: dict, plays: dict) -> str:
    return render_html(create_statement_data(invoice, plays))


def render_html(data: dict) -> str:
    result = f'<h1>Statement for {data["customer"]}</h1>\n'
    result += '<table>\n<tr><th>play</th><th>seats</th><th>cost</th></tr>\n'
    for perf in data['performances']:
        result += f'<tr><td>{perf["play"]["name"]}</td><td>{perf["audience"]}</td><td>{usd(perf["amount"])}</td></tr>\n'
    result += '</table>\n'
    result += f'<p>Amount owed is {usd(data["amount"])}</p>\n'
    result += f'<p>You earned {data["volume_credits"]} credits</p>\n'
    return result

