import os.path as path
import shutil

def getPath(filename) -> str:
    return path.join(path.dirname(__file__), filename)

def saveAs(src, dst):
        shutil.copy(src, dst)