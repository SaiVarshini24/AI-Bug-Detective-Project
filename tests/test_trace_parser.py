from bug_detective.trace_parser import parse_traceback

SAMPLE = """Traceback (most recent call last):
  File "app.py", line 10, in main
    user = load_profile(data)
  File "login.py", line 42, in load_profile
    return profile.bio.strip()
AttributeError: 'NoneType' object has no attribute 'strip'
"""


def test_frames_are_extracted_in_order():
    trace = parse_traceback(SAMPLE)
    assert [f.file for f in trace.frames] == ["app.py", "login.py"]
    assert [f.line for f in trace.frames] == [10, 42]


def test_exception_type_and_message():
    trace = parse_traceback(SAMPLE)
    assert trace.exception_type == "AttributeError"
    assert trace.message == "'NoneType' object has no attribute 'strip'"


def test_crash_frame_is_innermost():
    trace = parse_traceback(SAMPLE)
    assert trace.crash_frame.file == "login.py"


def test_garbage_input_does_not_crash():
    trace = parse_traceback("this is not a traceback")
    assert trace.frames == []
    assert trace.crash_frame is None