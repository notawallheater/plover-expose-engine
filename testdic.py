from plover import log

import exposeengine
from exposeengine import *

#log.error('in dic')
#log.error(f"{dir(exposeengine)}")
#log.error(f"{dir(exposeengine.extension)}")
#log.error(f"{dir(exposeengine.extension.ExposeEngine)}")
#log.error(f"{dir(exposeengine.extension.ExposeEngine.engine)}")

_dic_engine_ref = exposeengine.extension.ExposeEngine.engine

LONGEST_KEY = 1

def lookup(stroke):
    return "a"
