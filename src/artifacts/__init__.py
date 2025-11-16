import click

def main() -> None:
    # サブコマンドの登録
    group = click.Group()
    register_subcommands(group)
    group()

def register_subcommands(group):
    '''
    サブコマンドの登録
    '''
    pass
