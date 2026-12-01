from pathlib import Path
import sys


def get_resource_path(filename):
    """Путь к ресурсу, включённому в сборку PyInstaller."""
    base_path = Path(__file__).resolve().parent
    return base_path / "resources" / filename


def get_user_resource_path(filename):
    """Путь к пользовательскому файлу в папке resources рядом с приложением."""
    if getattr(sys, "frozen", False):
        base_path = Path(sys.executable).resolve().parent
    else:
        base_path = Path(__file__).resolve().parent

    return base_path / "resources" / filename


def resource_path(relative_path):
    """Универсальный путь к файлу внутри каталога приложения."""
    if getattr(sys, "frozen", False):
        base_path = Path(sys.executable).resolve().parent
    else:
        base_path = Path(__file__).resolve().parent

    return base_path / relative_path


def config_path():
    """Путь к внешнему config.ini рядом с приложением."""
    if getattr(sys, "frozen", False):
        base_path = Path(sys.executable).resolve().parent
    else:
        base_path = Path(__file__).resolve().parent

    return base_path / "config.ini"
