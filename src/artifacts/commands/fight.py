import asyncio
import click

from artifacts import api


@click.command()
@click.argument('charcter', type=str)
def fight(charcter):

    path = f'/my/{charcter}/action/fight'
    response = asyncio.run(api.send_request(
        url_path=path,
        method='POST',
        data={},
    ))

    if response is None:
        return

    click.echo(response)
