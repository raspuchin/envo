"""Init for the package."""

import logging

from rich.logging import RichHandler

from env_switcher.envs import get_parsed_envs, set_env
from env_switcher.exceptions import EnvironmentNotFoundError, InvalidEnvironmentError
from env_switcher.parser import TOMLParser

__all__ = [
    "EnvironmentNotFoundError",
    "InvalidEnvironmentError",
    "TOMLParser",
    "get_parsed_envs",
    "set_env",
]


logging.basicConfig(level="NOTSET", handlers=[RichHandler()])
