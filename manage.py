from flask_migrate import Migrate
from flask.cli import FlaskGroup

from flaskapp import create_app
from flaskapp import db
from flaskapp.config import DevelopmentConfig

app = create_app(config_class=DevelopmentConfig)
migrate = Migrate(app, db)
cli = FlaskGroup(create_app=lambda: app)

if __name__ == "__main__":
    cli()
