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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.io.Writer import Writer


@java_inherited_overloads
class NullWriter(Writer):
    NULL_WRITER = None

    def __init__(self):
        super(NullWriter, self).__init__()
    

    # throws IOException
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(c="int")
    def write_j1_1(self, c):
        pass
    

    # throws IOException
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(cbuf="list[str]", off="int", len_="int")
    def write_j3_1(self, cbuf, off, len_):
        pass
    

    # throws IOException
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(str_="str")
    def write_j1_2(self, str_):
        pass
    

    # throws IOException
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(str_="str", off="int", len_="int")
    def write_j3_2(self, str_, off, len_):
        pass

    def write(self, *args):
        if len(args) == 1 and True and isinstance(args[0], (int, long)) and not isinstance(args[0], bool):
            return NullWriter.__dict__["write_j1_1"].__get__(self, NullWriter)(*args)
        if len(args) == 1:
            return NullWriter.__dict__["write_j1_2"].__get__(self, NullWriter)(*args)
        if len(args) == 3 and True and (args[0] is None or (isinstance(args[0], list) and (len(args[0]) == 0 or isinstance(args[0][0], basestring)))) and isinstance(args[1], (int, long)) and not isinstance(args[1], bool) and isinstance(args[2], (int, long)) and not isinstance(args[2], bool):
            return NullWriter.__dict__["write_j3_1"].__get__(self, NullWriter)(*args)
        if len(args) == 3:
            return NullWriter.__dict__["write_j3_2"].__get__(self, NullWriter)(*args)
        implementation = NullWriter.__dict__.get("write_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, NullWriter)(*args)
        return super(NullWriter, self).write(*args)
    

    # throws IOException
    def flush(self):
        pass
    

    # throws IOException
    def close(self):
        pass
# from java.io.IOException import IOException


def _NullWriter_NULL_WRITER():
    return NullWriter()

lazy_static(NullWriter, "NULL_WRITER", _NullWriter_NULL_WRITER)

