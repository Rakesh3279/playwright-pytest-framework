import os
from dataclasses import dataclass
from pathlib import Path

import yaml
from dotenv import load_dotenv

CONFIG_DIR = Path(__file__).parent


@dataclass(frozen=True)
class Timeouts:
    default_ms: int
    navigation_ms: int


@dataclass(frozen=True)
class BrowserSettings:
    headless: bool
    slow_mo_ms: int


@dataclass(frozen=True)
class Config:
    env: str
    base_url: str
    api_url: str
    timeouts: Timeouts
    browser: BrowserSettings
    test_user_email: str | None
    test_user_password: str | None


def load_config() -> Config:
    load_dotenv()

    env = os.getenv("ENV", "dev").lower()
    config_file = CONFIG_DIR / f"{env}.yaml"
    if not config_file.exists():
        raise FileNotFoundError(
            f"No config for ENV={env}. Expected {config_file}. "
            f"Available: {[p.stem for p in CONFIG_DIR.glob('*.yaml')]}"
        )

    with config_file.open() as f:
        raw = yaml.safe_load(f)

    base_url = os.getenv("BASE_URL", raw["base_url"])

    return Config(
        env=raw["env"],
        base_url=base_url,
        api_url=raw["api_url"],
        timeouts=Timeouts(**raw["timeouts"]),
        browser=BrowserSettings(**raw["browser"]),
        test_user_email=os.getenv("TEST_USER_EMAIL"),
        test_user_password=os.getenv("TEST_USER_PASSWORD"),
    )
