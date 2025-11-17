# 認証トークン
import dataclasses
import json

@dataclasses.dataclass
class Setting:
    token: str

def load_setting() -> Setting:
    with open('./setting/setting.json', 'r') as f:
        setting = json.load(f)

        setting = Setting(
            token=setting['token'],
        )

        return setting