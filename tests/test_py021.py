import pytest

from solutions.PY_021.solution import contained_path


def test_nested(tmp_path): assert contained_path(tmp_path,'a/b')==(tmp_path/'a/b').resolve()
def test_parent_rejected(tmp_path):
 with pytest.raises(ValueError,match='escapes'): contained_path(tmp_path,'../outside')
def test_absolute_rejected(tmp_path):
 with pytest.raises(ValueError,match='absolute'): contained_path(tmp_path,tmp_path.parent)
def test_symlink_rejected(tmp_path):
 outside=tmp_path.parent/'outside-target'; outside.mkdir(exist_ok=True); link=tmp_path/'escape'
 try: link.symlink_to(outside,target_is_directory=True)
 except (OSError,NotImplementedError): pytest.skip('symlink unavailable')
 with pytest.raises(ValueError): contained_path(tmp_path,'escape/file')
