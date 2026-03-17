# Easy Logging

`easy_logging` is a small helper library for consistent Python logging setup.

## Installation

```bash
pip install easy-logging
```

## Usage

```python
from easy_logging import setup_logger

logger = setup_logger(
    name="my-app",
    log_level="INFO",
    log_to_file=False,
)

logger.info("hello")
```
