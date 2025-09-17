from importlib import import_module
from app.config.blueprints import blueprints

def register_blueprints(app):
    for bp_path in blueprints:
        module_name, bp_name = bp_path.split(":")
        module = import_module(module_name)
        bp = getattr(module, bp_name)
        app.register_blueprint(bp, url_prefix="/api/v1")
