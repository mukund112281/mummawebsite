import shutil
from pathlib import Path

from flask_frozen import Freezer

from mumma.app_main import app

build_dir = Path(__file__).resolve().parent / 'build'
app.config['FREEZER_DESTINATION'] = str(build_dir)

freezer = Freezer(app)
if __name__ == '__main__':
    if build_dir.exists():
        shutil.rmtree(build_dir)
    freezer.freeze()
