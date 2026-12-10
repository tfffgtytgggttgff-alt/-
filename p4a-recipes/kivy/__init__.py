import os
import inspect
from pythonforandroid.recipes.kivy import KivyRecipe as _KivyRecipe


_PARENT_DIR = os.path.dirname(inspect.getfile(_KivyRecipe))


def _abs_patch(p):
    if isinstance(p, tuple):
        return (os.path.join(_PARENT_DIR, p[0]),) + p[1:]
    return os.path.join(_PARENT_DIR, p)


class KivyRecipe(_KivyRecipe):
    # Keep the runtime dependencies Kivy actually needs.
    # `filetype` is imported by kivy/core/image/__init__.py at runtime.
    # We deliberately DROP `requests` (and its transitive tree:
    # charset-normalizer, certifi, chardet, idna, urllib3, six) because
    # requests drags in charset-normalizer 3.x whose Android wheels
    # cannot be installed by p4a's host pip.
    python_depends = ['filetype']

    @property
    def patches(self):
        return [_abs_patch(p) for p in _KivyRecipe.patches]


recipe = KivyRecipe()
