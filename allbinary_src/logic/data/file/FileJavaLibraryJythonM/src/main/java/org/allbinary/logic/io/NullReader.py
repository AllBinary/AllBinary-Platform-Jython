# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
# 
# By agreeing to this license you and any business entity you represent are 
# legally bound to the AllBinary Open License Version 1 legal agreement. 
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from 
# AllBinary or the root directory of AllBinary's AllBinary Platform repository. 
# 
# Created By: Travis Berthelot 
#  
# Generated Code Do Not Modify
# package org.allbinary.logic.io

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.io.Reader import Reader


@java_inherited_overloads
class NullReader(Reader):
    NULL_READER = None

    def __init__(self):
        super(NullReader, self).__init__()
    

    # throws IOException
    def read_j0(self):
        return -1
    

    # throws IOException
    def read_j3(self, cbuf, off, len_):
        return -1

    def read(self, *args):
        implementation = NullReader.__dict__.get("read_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullReader)(*args)
        return super(NullReader, self).read(*args)
    

    # throws IOException
    def ready(self):
        return False
    

    # throws IOException
    def skip(self, n):
        return 0
    

    def close(self):
        pass
# from java.io.IOException import IOException


def _NullReader_NULL_READER():
    return NullReader()

lazy_static(NullReader, "NULL_READER", _NullReader_NULL_READER)

