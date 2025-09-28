from flask import Flask
import os
import yaml
from dotenv import load_dotenv
from logger import CustomLogger
from config import AppConfig

load_dotenv()

def create_app():
    app=Flask(__name__,template_folder='templates')

    app_config=AppConfig()
    app.config.update(app_config.config)

    logger=CustomLogger().get_logger()
    logger.info('Flask application starting')

    from .routes import main as main_blueprint
    app.register_blueprint(main_blueprint)
    return app