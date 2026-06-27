import os
import cv2
import psycopg2
from flask import Flask, Blueprint, render_template, Response, request, redirect, url_for, flash
from flask_cors import CORS

def create_app(test_config=None):
    # create and configure the app
    app = Flask(__name__, instance_relative_config=True)
    CORS(app)

    # Initialise database
    app.config.from_mapping(
        SECRET_KEY='dev',
        # PostgreSQL configuration
        DB_HOST=os.environ.get('DB_HOST', 'localhost'),
        DB_PORT=os.environ.get('DB_PORT', '5432'),
        DB_NAME=os.environ.get('DB_NAME', 'test_db'),
        DB_USER=os.environ.get('DB_USER', 'admin'),
        DB_PASSWORD=os.environ.get('DB_PASSWORD', 'root'),
        UPLOAD_FOLDER=os.path.join(app.instance_path, 'uploads')
    )
    
    if test_config is None:
        # load the instance config, if it exists, when not testing
        app.config.from_pyfile('config.py', silent=True)
    else:
        # load the test config if passed in
        app.config.from_mapping(test_config)

    # ensure the instance folder exists
    try:
        os.makedirs(app.instance_path)
        os.makedirs(app.config['UPLOAD_FOLDER'])
    except OSError:
        pass
    
    # Camera Preview
    # camera = cv2.VideoCapture(0)

    # def gen_frames():
    #     while True:
    #         success, frame = camera.read()
    #         if not success:
    #             break
    #         else:
    #             # encode frame as JPEG
    #             frame = cv2.resize(frame, (640, 480))
    #             ret, buffer = cv2.imencode('.jpg', frame)
    #             frame_bytes = buffer.tobytes()
    #             # yield in multipart format
    #             yield (b'--frame\r\n'
    #                    b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
                
    
    # import and register blueprints
    from .routes.home import home_bp
    app.register_blueprint(home_bp)

    # optional simple test route
    @app.route('/hello')
    def hello():
        return 'Hello, World!'

    def get_db_connection():
        conn = psycopg2.connect(
            host=app.config['DB_HOST'],
            port=app.config['DB_PORT'],
            database=app.config['DB_NAME'],
            user=app.config['DB_USER'],
            password=app.config['DB_PASSWORD']
        )
        return conn 
        
        
    return app
