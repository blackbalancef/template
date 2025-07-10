from functools import cached_property
import json
from pathlib import Path
import subprocess
from loguru import logger

from pydantic import BaseModel, PostgresDsn, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Version(BaseModel):
    version: str
    build: str
    commit: str
    branch: str


class AppSettings(BaseSettings):
    APP_NAME: str
    APP_RELOAD: bool = True
    APP_PORT: int
    APP_HOST: str

    POSTGRES_USER: str
    POSTGRES_PASSWORD: SecretStr
    POSTGRES_HOST: str
    POSTGRES_PORT: int
    POSTGRES_DB: str

    model_config = SettingsConfigDict(env_file='.env')

    @cached_property
    def app_version(self) -> str:
        logger.info('Getting app version')
        with Path('version.json').open() as f:

            def get_git_info():
                try:
                    commit = subprocess.check_output(['git', 'rev-parse', 'HEAD']).decode('utf-8').strip()
                except Exception:
                    commit = 'unknown'
                try:
                    branch = (
                        subprocess.check_output(['git', 'rev-parse', '--abbrev-ref', 'HEAD']).decode('utf-8').strip()
                    )
                except Exception:
                    branch = 'unknown'
                return commit, branch

            commit, branch = get_git_info()
            commit = commit[:7] if commit != 'unknown' else commit
            data = Version.model_validate({**json.load(f), 'commit': commit, 'branch': branch})
            return (
                'version: '
                + data.version
                + ' build: '
                + data.build
                + ' commit: '
                + data.commit
                + ' branch: '
                + data.branch
            )

    def _get_db_uri(self, scheme: str) -> str:
        """Return sync or async postgresql uri."""
        return str(
            PostgresDsn.build(
                scheme=scheme,
                username=self.POSTGRES_USER,
                password=self.POSTGRES_PASSWORD.get_secret_value(),
                host=self.POSTGRES_HOST,
                port=self.POSTGRES_PORT,
                path=self.POSTGRES_DB,
            )
        )

    @property
    def async_db_uri(self) -> str:
        """Return async postgresql uri."""
        return self._get_db_uri(scheme='postgresql+asyncpg')


app_settings = AppSettings()
