# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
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

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading
from ab.java.io.InputStream import InputStream


@java_inherited_overloads
class AbFileInputStream(InputStream):
    _lock = threading.RLock()
    def _java_defaults(self):
        vars(self).setdefault("lockObject", None)
        vars(self).setdefault("fileInputStream", None)

    def _init_fields(self):
        self.lockObject = object()
        if "fileInputStream" not in vars(self): self.fileInputStream = None
    

    @java_hints(fileInputStream="FileInputStream")
    def __init__(self, fileInputStream):
        AbFileInputStream._java_defaults(self)
        from ab.java.io.FileInputStream import FileInputStream
        from ab.java.io.FileNotFoundException import FileNotFoundException
        super(AbFileInputStream, self).__init__()
        AbFileInputStream._init_fields(self)
        self.fileInputStream = fileInputStream
    

    @java_hints(readlimit="int")
    def mark(self, readlimit):
        self.fileInputStream.mark(readlimit)
    

    def markSupported(self):
        return self.fileInputStream.markSupported()
    

    # throws IOException
    def reset(self):
        with java_monitor(self.lockObject):
            self.fileInputStream.reset()
    

    # throws IOException
    def available(self):
        return self.fileInputStream.available()
    

    # throws IOException
    def close(self):
        self.fileInputStream.close()
    

    def getChannel(self):
        return self.fileInputStream.getChannel()
    

    # throws IOException
    def read_j0(self):
        return self.fileInputStream.read()
    

    # throws IOException
    @java_hints(b="list[int]")
    def read_j1(self, b):
        return self.fileInputStream.read(b)
    

    # throws IOException
    @java_hints(buffer="list[int]", offset="int", count="int")
    def read_j3(self, buffer, offset, count):
        return self.fileInputStream.read(buffer, offset, count)

    def read(self, *args):
        implementation = AbFileInputStream.__dict__.get("read_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbFileInputStream)(*args)
        return super(AbFileInputStream, self).read(*args)
    

    # throws IOException
    @java_hints(n="long")
    def skip(self, n):
        return self.fileInputStream.skip(n)
# from java.io.FileInputStream import FileInputStream
# from java.io.FileNotFoundException import FileNotFoundException
# from java.io.IOException import IOException
# from java.nio.channels.FileChannel import FileChannel


