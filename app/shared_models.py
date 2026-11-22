"""CyModelHub integration for this Tool’s model catalogue."""
from cytools_core.model_assets import ModelAssets, discovered, package

assets = ModelAssets()


def detect_local_models():
    from audiostudio import models
    return [record for info in models.catalog().values()
            if (record := discovered(models.private_directory(info), models.hub_package(info)))]
