import click
import httpx
from artifacts.setting import load_setting


SERVER = 'https://api.artifactsmmo.com'

async def send_request(url_path: str, method: str, data: dict) -> dict[str, object] | None:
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
            response = response.json()

            if 'error' in response:
                 error = response['error']
                 click.echo(f'error[{error['code']}] {error['message']}', err=True)
                 return None
            else:
                return response

    except Exception as e:
            click.echo(f'An error occurred during the request: {e}', err=True)
            return None
