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
    # move
    from artifacts.commands.move import move
    group.add_command(move)

    # fight
    from artifacts.commands.fight import fight
    group.add_command(fight)

if __name__ == '__main__':
    main()
