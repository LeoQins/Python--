print("Import packapge successfully!")
from .module1 import greet1,greet2

__all__ = ["greet1", "greet2"]#这样可以在import my_package时，能直接使用：mypackage.greet1()

