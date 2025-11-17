import click
import httpx
from artifacts.setting import load_setting


SERVER = 'https://api.artifactsmmo.com'

async def send_request(url_path: str, method: str, data: dict):
    # エンドポイントURLの構築
    url = f'{SERVER}{url_path}'
    
    # リクエストヘッダー
    setting = load_setting()
    headers = {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'Authorization': f'Bearer {setting.token}',
    }

    try:
        async with httpx.AsyncClient() as client:
            response = await client.request(
                method=method,
                url=url,
                headers=headers,
                json=data,
            )
            return response.json()
    except Exception as e:
            click.echo(f'An error occurred during the request: {e}')
