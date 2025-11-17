import asyncio
import click

from artifacts import api


@click.command()
@click.argument('charcter', type=str)
@click.argument('x', type=int)
@click.argument('y', type=int)
def move(charcter, x, y):
    data = {
        'x': x,
        'y': y,
    }

    path = f'/my/{charcter}/action/move'
    response = asyncio.run(api.send_request(
        url_path=path,
        method='POST',
        data=data
    ))

    if response is None:
        return

    click.echo(response)
