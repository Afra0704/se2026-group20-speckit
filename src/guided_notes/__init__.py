from flask import Flask, jsonify, render_template, request

from . import db, http
from .auth import check_csrf, csrf_token
from .config import defaults


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(defaults(app.instance_path))
    if test_config:
        app.config.update(test_config)
    if not app.secret_key:
        raise RuntimeError("Set GUIDED_NOTES_SECRET_KEY before starting the application.")
    if app.config['TEACHER_AUTH_MODE'] not in ('google','test_password') or (app.config['TEACHER_AUTH_MODE']=='test_password' and not app.testing):
        raise RuntimeError('Password authentication is only available in explicit TESTING fixtures.')
    from .branding import template_context
    app.context_processor(template_context)
    db.init_app(app)
    http.init_app(app)

    from .activities.init_teacher import init_teacher
    from .activities.state_routes import state
    from .activities.student_routes import student
    from .activities.teacher_routes import teacher
    from .quiz.activity_routes import quiz
    from .quiz.repository import accept, progress
    from .quiz.settlement import recover_pending, settled

    app.config.setdefault("ACCEPT_SUBMISSION", accept)
    app.config.setdefault("GET_PROGRESS", progress)
    app.config.setdefault("GET_SETTLED_RESULTS", settled)

    app.cli.add_command(init_teacher)
    if app.config["CLASSROOM_MODE"]:
        from .activities.classroom_routes import rooms

        blueprints = (teacher, rooms, quiz)
    else:
        blueprints = (teacher, student, state, quiz)
    for blueprint in blueprints:
        app.register_blueprint(blueprint)
    notes = app.config.get("NOTES_BLUEPRINT")
    from .notes.repository import init_schema
    from .notes.cli import register_flask_cli
    from .notes.routes import a1_range, taipei_time
    if notes is None:
        from .notes.routes import notes
    with app.app_context():
        init_schema()
        recover_pending()
    app.register_blueprint(notes)
    register_flask_cli(app)
    app.jinja_env.filters["notes_a1"] = a1_range
    app.jinja_env.filters["notes_time"] = taipei_time
    app.jinja_env.globals["csrf_token"] = csrf_token
    if app.config['TEACHER_AUTH_MODE'] == 'google':
        from .google_login.routes import google_login, safe_status
        from .google_login.log_redaction import install
        install()
        app.register_blueprint(google_login)

        @app.context_processor
        def identity_context():
            return {'google_session': safe_status()}

    if app.config["TEACHER_AUTH_MODE"] == "google" and app.config["CLASSROOM_MODE"]:
        from .workspace.repository import initialize as initialize_workspace
        with app.app_context():
            initialize_workspace()
        from .workspace.routes import workspace
        app.register_blueprint(workspace)

    @app.get("/")
    def index():
        if app.config['TEACHER_AUTH_MODE'] == 'google':
            return render_template('identity/home.html')
        return student_entry()

    @app.get('/student')
    def student_entry():
        template = "activities/student_join.html" if app.config["CLASSROOM_MODE"] else "activities/student.html"
        page = render_template(template, csrf=csrf_token(), role="student")
        if app.config["CLASSROOM_MODE"]:
            from .activities.classroom_tabs import set_browser_cookie
            return set_browser_cookie(app.make_response(page))
        return page

    @app.get('/student/classrooms/<classroom_id>')
    def student_room(classroom_id):
        if not app.config['CLASSROOM_MODE']:
            raise http.ApiError(404, 'CLASSROOM_NOT_FOUND')
        return render_template('activities/student_room.html', classroom_id=classroom_id, csrf=csrf_token())

    @app.get("/csrf")
    def csrf():
        return jsonify(csrf=csrf_token())

    @app.before_request
    def protect_writes():
        if app.config["CLASSROOM_MODE"] and request.endpoint in {"teacher.create", "teacher.start", "teacher.close"}:
            raise http.ApiError(404, "ACTIVITY_NOT_FOUND")
        if request.method in {"POST", "PUT", "PATCH", "DELETE"}:
            check_csrf()

    return app
