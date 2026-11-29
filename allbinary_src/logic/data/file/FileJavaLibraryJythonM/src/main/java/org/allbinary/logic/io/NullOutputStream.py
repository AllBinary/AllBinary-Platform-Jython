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
from ab.java.io.OutputStream import OutputStream


@java_inherited_overloads
class NullOutputStream(OutputStream):
    NULL_OUTPUT_STREAM = None

    def __init__(self):
        super(NullOutputStream, self).__init__()
    

    # throws IOException
    def write_j1(self, b):
        pass
    

    # throws IOException
    def write_j3(self, b, off, len_):
        pass

    def write(self, *args):
        implementation = NullOutputStream.__dict__.get("write_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullOutputStream)(*args)
        return super(NullOutputStream, self).write(*args)
    

    def close(self):
        pass
# from java.io.IOException import IOException


def _NullOutputStream_NULL_OUTPUT_STREAM():
    return NullOutputStream()

lazy_static(NullOutputStream, "NULL_OUTPUT_STREAM", _NullOutputStream_NULL_OUTPUT_STREAM)

