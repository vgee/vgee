import unittest
import os
import importlib
from unittest.mock import patch
import config as config_module

Config = config_module.Config

class TestConfig(unittest.TestCase):
    def test_token(self):
        with patch.dict(os.environ, {"BOT_TOKEN": "test_token"}, clear=False):
            reloaded = importlib.reload(config_module)
            self.assertEqual(reloaded.Config.TOKEN, "test_token")

    def test_default_setting(self):
        self.assertEqual(Config.DEFAULT_SETTING, "default_value")

if __name__ == "__main__":
    unittest.main()
