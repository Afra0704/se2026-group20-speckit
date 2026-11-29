"""Rendered branding and compatibility, synthetic credentials and temporary databases only."""
from html.parser import HTMLParser

from google_support import google_app, google_teacher, post

BRAND = '超級有料的搶答系統'


class Document(HTMLParser):
    def __init__(self, response):
        super().__init__()
        self.nodes, self.main_links, self.title, self.text = [], [], '', ''
        self.stack = []
        self.feed(response.get_data(as_text=True))

    def handle_starttag(self, tag, attrs):
        value = dict(attrs)
        self.nodes.append((tag, value))
        if tag == 'a' and 'main' in self.stack:
            self.main_links.append(value.get('href'))
        if tag not in {'input', 'img', 'meta', 'link', 'br', 'hr', 'source'}:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag in self.stack:
            self.stack = self.stack[:len(self.stack) - 1 - self.stack[::-1].index(tag)]

    def handle_data(self, data):
        self.text += data
        if 'title' in self.stack:
            self.title += data

    def elements(self, tag):
        return [attrs for name, attrs in self.nodes if name == tag]


def branded(response):
    assert response.status_code == 200, response.get_data(as_text=True)
    doc = Document(response)
    assert BRAND in doc.title
    assert len(doc.elements('main')) == 1
    assert len(doc.elements('title')) == 1
    links = [node['href'] for node in doc.elements('link') if node.get('rel') == 'stylesheet']
    assert links[0] == '/static/site.css'
    return doc


def test_home_has_two_roles_without_automatic_oauth(google_app):
    client = google_app.test_client()
    doc = branded(client.get('/'))
    assert doc.main_links == ['/teacher', '/student']
    assert '你是？' in doc.text
    assert '請選擇本次使用的身分' not in doc.text
    assert not doc.elements('form')
    assert not google_app.config['GOOGLE_PROVIDER'].calls


def test_login_preserves_post_csrf_error_and_home_only(google_app):
    doc = branded(google_app.test_client().get('/teacher/login?error=access_denied'))
    assert '/student' not in [a.get('href') for a in doc.elements('a')]
    assert '/' in doc.main_links
    assert any(f.get('method') == 'post' and f.get('action') == '/auth/google/start' for f in doc.elements('form'))
    assert any(i.get('name') == 'csrf_token' and i.get('value') for i in doc.elements('input'))
    assert not any(i.get('type') == 'password' for i in doc.elements('input'))
    assert any(n.get('role') == 'alert' for _, n in doc.nodes)


def test_student_join_keeps_numeric_and_tab_protocol_contract(google_app):
    response = google_app.test_client().get('/student')
    doc = branded(response)
    assert '課堂碼：' in doc.text and '組別：' in doc.text
    assert '/teacher' not in [a.get('href') for a in doc.elements('a')]
    main = doc.elements('main')[0]
    assert main.get('data-csrf') and main['data-page-protocol'] == '1'
    group = next(i for i in doc.elements('input') if i.get('name') == 'group_name')
    assert group['inputmode'] == 'numeric' and group['placeholder'] == '例如：1'
    assert any(n.get('id') == 'join-group-error' for _, n in doc.nodes)
    assert any('classroom_browser=' in h and 'HttpOnly' in h for h in response.headers.getlist('Set-Cookie'))


def test_teacher_workspace_keeps_context_scripts_and_escaped_names(google_app, google_teacher):
    name = '<script>課程</script>'
    course = post(google_teacher, '/teacher/courses', title=name).json['course_id']
    prefix = '/teacher/workspace/courses/' + course
    for path in ['/teacher', '/teacher/workspace', prefix, prefix+'/lectures', prefix+'/classrooms']:
        response = google_teacher.get(path)
        doc = branded(response)
        assert not any(a.get('href') == '/student' for a in doc.elements('a'))
        assert any(s.get('src') == '/static/workspace.js' and s.get('type') == 'module' for s in doc.elements('script'))
        assert doc.elements('main')[0]['data-role'] == 'teacher'
        if path.startswith(prefix):
            assert doc.elements('main')[0]['data-course-id'] == course
            assert '&lt;script&gt;課程&lt;/script&gt;' in response.get_data(as_text=True)
            assert not any(n == 'script' and not a.get('src') for n, a in doc.nodes)


def test_notes_and_errors_keep_business_forms_and_one_main(google_app, google_teacher):
    assert google_teacher.get('/teacher/notes/export-previews').location=='/teacher/workspace'
    for path in ['/teacher/notes']:
        doc = branded(google_teacher.get(path, headers={'Accept': 'text/html'}))
        assert any(s.get('src') == '/notes-static/notes.js' or s.get('src', '').endswith('/notes.js') for s in doc.elements('script'))
    response = google_teacher.get('/teacher/notes/operations/missing', headers={'Accept': 'text/html'})
    assert response.status_code == 404
    doc = Document(response)
    assert BRAND in doc.title and len(doc.elements('main')) == 1
    assert any(n.get('role') == 'alert' for _, n in doc.nodes)


def test_json_endpoints_do_not_inject_brand_markup(google_teacher):
    response = google_teacher.get('/teacher/courses')
    assert response.status_code == 200
    assert set(response.json) == {'courses'}
    assert BRAND not in response.get_data(as_text=True)


def test_joined_student_preserves_feedback_protocol_and_script_order(classroom_app, classroom_setup):
    _, room = classroom_setup
    response = classroom_app.test_client().get('/student/classrooms/' + room['classroom_id'])
    doc = branded(response)
    main = doc.elements('main')[0]
    assert main['data-classroom-id'] == room['classroom_id']
    assert main['data-page-protocol'] == '1' and main['data-csrf']
    assert {'state', 'message', 'questions', 'rejoin', 'recover', 'closed-notice',
            'access-notice', 'room-content', 'results'} <= {a.get('id') for _, a in doc.nodes}
    scripts = [s.get('src') for s in doc.elements('script')]
    assert scripts == ['/static/quiz-submission.js', '/static/student-view-drafts.js', '/static/discussion-wall.js', '/static/student-room.js']
    assert any(a.get('id') == 'student-home' and a.get('href') == '/' for a in doc.elements('a'))
    assert 'Guided Notes' not in doc.text
