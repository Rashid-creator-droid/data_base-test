import logging
import os
import datetime

import pytest
from _pytest.fixtures import FixtureRequest
from py_selenium_auto.browsers.browser_services import BrowserServices
from py_selenium_auto_core.logging.logger import Logger
from py_selenium_auto_core.utilities.root_path_helper import RootPathHelper

from db.config.json_loader import DataLoader
from db.db_halper.db_halper import DatabaseHelper
from db.enums.status_enum import TestStatusEnum
from db.utils.metadata_provider import MetadataProvider
from db.utils.result_recorder import ResultRecorder
from userinyerface.browsers.custom_startup import CustomStartup
