import pytest
from solutions.PY_009.solution import Field, Record
class User(Record):
    name=Field(validator=lambda x:isinstance(x,str) and bool(x))
    age=Field(validator=lambda x:isinstance(x,int) and not isinstance(x,bool) and x>=0,default=0)
class Admin(User): role=Field(validator=lambda x:x in {"reader","owner"},default="reader")
class Adult(Admin): age=Field(validator=lambda x:isinstance(x,int) and not isinstance(x,bool) and x>=18,default=18)
def test_defaults_and_isolation():
    a,b=User(),User(); a.name="Ada"; assert a.age==b.age==0 and "name" not in b.__dict__
def test_mro_override():
    x=Adult(); x.name="Lin"; assert x.validate_complete()=={"name":"Lin","age":18,"role":"reader"}
def test_invalid_and_missing():
    with pytest.raises(ValueError): User().validate_complete()
    with pytest.raises(ValueError): User().age=True
    with pytest.raises(ValueError): Adult().age=17
    with pytest.raises(ValueError): Adult().age=True
