"""Init for the package."""

import logging

from rich.logging import RichHandler

from envo import cli
from envo.envs import get_parsed_envs, set_env
from envo.exceptions import EnvironmentNotFoundError, InvalidEnvironmentError
from envo.parser import TOMLParser

__all__ = [
    "EnvironmentNotFoundError",
    "InvalidEnvironmentError",
    "TOMLParser",
    "cli",
    "get_parsed_envs",
    "set_env",
]

__version__ = "0.1.0"


logging.basicConfig(level="NOTSET", handlers=[RichHandler()])
