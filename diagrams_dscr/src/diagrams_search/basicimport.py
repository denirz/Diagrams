"""
пробуем импортировать Diagram Module  и смотреть какие у него  сеть подмодули
"""

import diagrams.saas
import  diagrams
from diagrams import *
import inspect
import importlib
import pkgutil
def inspect_d():
    # res  = inspect.getmembers(diagrams)
    # assert isinstance(res,list)
    # for i in res:
    #     print(i)
    # print("-=-"*10)
    # r = importlib.util.find_spec("diagrams", package=diagrams)
    # print(r.__doc__)
    print("-=-"*10)
    r = pkgutil.get_loader(diagrams)
    modulepath = os.path.dirname(r.path)
    print(f"Looking submodules in {modulepath}")
    r = pkgutil.iter_modules([modulepath,])
    for i in r:
        print(i.name)
        print(i.ispkg)
        print(i.module_finder)
        print(os.path.join(modulepath,i.name))
        spec = importlib.import_module(os.path.join(modulepath,i.name))
        print(f"spec={spec}")
        module = importlib.util.module_from_spec(spec)
        print(spec)
        # module = importlib.util.module_from_spec(spec)

        print(module)
    # pass