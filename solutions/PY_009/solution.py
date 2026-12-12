from typing import Any


class Field:
    def __init__(self, *, validator, default: Any = None):
        self.validator, self.default, self.name = validator, default, ""

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, instance, owner=None):
        return self if instance is None else instance.__dict__.get(self.name, self.default)

    def __set__(self, instance, value):
        if not self.validator(value):
            raise ValueError(f"invalid value for {self.name}")
        instance.__dict__[self.name] = value


class Record:
    @classmethod
    def fields(cls):
        result = {}
        for base in reversed(cls.__mro__):
            for name, value in vars(base).items():
                if isinstance(value, Field):
                    result[name] = value
        return result

    def validate_complete(self):
        missing = [
            name
            for name, field in self.fields().items()
            if name not in self.__dict__ and field.default is None
        ]
        if missing:
            raise ValueError(f"missing fields: {', '.join(missing)}")
        return {name: getattr(self, name) for name in self.fields()}
