def test_contextless_export_returns_courses(classroom_teacher):
    response=classroom_teacher.get('/teacher/notes/export-previews')
    assert response.status_code==303
    assert response.location=='/teacher/workspace'


def test_no_independent_export_navigation(classroom_teacher):
    page=classroom_teacher.get('/teacher/notes').get_data(as_text=True)
    assert 'href="/teacher/notes/export-previews"' not in page
