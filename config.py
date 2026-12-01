import configparser
from resource_paths import config_path


config = configparser.ConfigParser()
config_file = config_path()

if not config_file.exists():
    raise FileNotFoundError(
        f"Файл настроек не найден: {config_file}"
    )

config.read(config_file, encoding="utf-8")

DB_CONFIG = {
    "host": config.get("database", "host"),
    "database": config.get("database", "name"),
    "user": config.get("database", "user"),
    "password": config.get("database", "password"),
    "port": config.getint("database", "port")
}