class Dependency:
    def __init__(self, *requires):
        self.requires = tuple(requires)
        self.name = None

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, instance, owner=None):
        if instance is None:
            return self
        missing = [name for name in self.requires if name not in instance.__dict__]
        if missing:
            raise AttributeError(f"{self.name} requires {missing}")
        return tuple(instance.__dict__[name] for name in self.requires)

    def __set__(self, instance, value):
        raise AttributeError("dependency descriptors are read-only")


def dependency_order(namespace):
    graph = {name: value.requires for name, value in namespace.items()
             if isinstance(value, Dependency)}
    known = set(namespace) | set(graph)
    for name, dependencies in graph.items():
        unknown = set(dependencies) - known
        if unknown:
            raise ValueError(f"{name} references unknown dependencies: {sorted(unknown)}")
    temporary, permanent, result = set(), set(), []

    def visit(name):
        if name in permanent or name not in graph:
            return
        if name in temporary:
            raise ValueError(f"dependency cycle at {name}")
        temporary.add(name)
        for dependency in graph[name]:
            visit(dependency)
        temporary.remove(name)
        permanent.add(name)
        result.append(name)

    for name in graph:
        visit(name)
    return tuple(result)
