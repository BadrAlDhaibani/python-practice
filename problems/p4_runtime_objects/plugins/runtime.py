"""Runtime helpers.

Everything below is a placeholder so the tests can import it. PROBLEM.md says
what each one has to do.
"""


def apply_overrides(target, overrides):
    unapplied = []
    for key, value in overrides.items():
        if hasattr(target, key):
            setattr(target, key, value)
        else:
            unapplied.append(key)
    return sorted(unapplied)


def read_setting(target, dotted_path, default=None):
    path = dotted_path.split('.')
    current = target
    for p in path:
        if hasattr(current, p):
            current = getattr(current, p)
        else:
            return default
    return current


def attach_method(target, name, function):
    types.MethodType(function, target)
    setattr(target, name, function)


def patch_class(cls, name, function):
    setattr(cls, name, function)


class Registry:

    def __init__(self):
        self.dictionary = {}

    def register(self, name):
        def decorator(cls):
            if name in self.dictionary:
                raise ValueError
            else:
                self.dictionary[name] = cls
            return cls
        return decorator
    
    def create(self, name, *args, **kwargs):
        if name in self.dictionary:
            return self.dictionary[name](*args, **kwargs)
        else:
            raise KeyError
        
    
    def names(self):
        return sorted(self.dictionary.keys())
        
