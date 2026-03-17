import logging
import tempfile
import unittest
from pathlib import Path

from easy_logging import setup_logger


class SetupLoggerTests(unittest.TestCase):
    @staticmethod
    def _clear_handlers(logger: logging.Logger) -> None:
        for handler in list(logger.handlers):
            logger.removeHandler(handler)
            handler.close()

    def tearDown(self) -> None:
        for logger_name in (
            "easy_logging.tests.foreign_handlers",
            "easy_logging.tests.replace_handlers",
            "easy_logging.tests.no_file_default",
            "easy_logging.tests.with_file",
            "easy_logging.tests.invalid_level",
        ):
            self._clear_handlers(logging.getLogger(logger_name))

    def test_setup_does_not_clear_foreign_handlers_by_default(self) -> None:
        logger_name = "easy_logging.tests.foreign_handlers"
        logger = logging.getLogger(logger_name)
        self._clear_handlers(logger)

        foreign_handler = logging.NullHandler()
        logger.addHandler(foreign_handler)

        setup_logger(name=logger_name, replace_handlers=False)

        self.assertIn(foreign_handler, logger.handlers)

    def test_setup_respects_replace_handlers(self) -> None:
        logger_name = "easy_logging.tests.replace_handlers"
        logger = logging.getLogger(logger_name)
        self._clear_handlers(logger)

        foreign_handler = logging.NullHandler()
        logger.addHandler(foreign_handler)

        setup_logger(name=logger_name, replace_handlers=True)

        self.assertNotIn(foreign_handler, logger.handlers)

    def test_file_handler_not_created_by_default(self) -> None:
        logger_name = "easy_logging.tests.no_file_default"
        logger = logging.getLogger(logger_name)
        self._clear_handlers(logger)

        setup_logger(name=logger_name)

        self.assertFalse(
            any(isinstance(h, logging.FileHandler) for h in logger.handlers)
        )

    def test_file_handler_created_when_enabled(self) -> None:
        logger_name = "easy_logging.tests.with_file"
        logger = logging.getLogger(logger_name)
        self._clear_handlers(logger)

        with tempfile.TemporaryDirectory() as temp_dir:
            log_file = str(Path(temp_dir) / "app.log")
            setup_logger(name=logger_name, log_to_file=True, log_file=log_file)
            logger.info("message")

            self.assertTrue(Path(log_file).exists())
            self._clear_handlers(logger)

    def test_invalid_log_level_raises(self) -> None:
        with self.assertRaises(ValueError):
            setup_logger(
                name="easy_logging.tests.invalid_level", log_level="NOT_A_LEVEL"
            )


if __name__ == "__main__":
    unittest.main()
