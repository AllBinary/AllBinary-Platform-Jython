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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.io.OutputStream import OutputStream


@java_inherited_overloads
class AbFileOutputStream(OutputStream):
    def _java_defaults(self):
        vars(self).setdefault("fileOutputStream", None)

    def _init_fields(self):
        if "fileOutputStream" not in vars(self): self.fileOutputStream = None
    

    # throws FileNotFoundException
    @staticmethod
    @java_hints(file="AbFile")
    def createFromAbFile(file):
        from ab.java.io.FileNotFoundException import FileNotFoundException
        from ab.java.io.FileOutputStream import FileOutputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil
        return AbFileOutputStream(FileOutputStream(AbFileNativeUtil.get(file)))
    

    # throws FileNotFoundException
    @staticmethod
    @java_hints(file="AbFile", append="bool")
    def createFromAbFileAppend(file, append):
        from ab.java.io.FileNotFoundException import FileNotFoundException
        from ab.java.io.FileOutputStream import FileOutputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        return AbFileOutputStream(FileOutputStream(file.getPath()))
    

    # throws FileNotFoundException
    @staticmethod
    @java_hints(name="str")
    def createFromFilePath(name):
        from ab.java.io.FileNotFoundException import FileNotFoundException
        from ab.java.io.FileOutputStream import FileOutputStream
        return AbFileOutputStream(FileOutputStream(name))
    

    # throws FileNotFoundException
    @staticmethod
    @java_hints(name="str", append="bool")
    def createFromFilePathAppend(name, append):
        from ab.java.io.FileNotFoundException import FileNotFoundException
        from ab.java.io.FileOutputStream import FileOutputStream
        return AbFileOutputStream(FileOutputStream(name))
    

    @java_hints(fileOutputStream="FileOutputStream")
    def __init__(self, fileOutputStream):
        AbFileOutputStream._java_defaults(self)
        from ab.java.io.FileNotFoundException import FileNotFoundException
        from ab.java.io.FileOutputStream import FileOutputStream
        super(AbFileOutputStream, self).__init__()
        AbFileOutputStream._init_fields(self)
        self.fileOutputStream = fileOutputStream
    

    # throws IOException
    def close(self):
        self.fileOutputStream.close()
    

    def getChannel(self):
        return self.fileOutputStream.getChannel()
    

    # throws IOException
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(buffer="list[int]")
    def write_j1_1(self, buffer):
        self.fileOutputStream.write(buffer)
    

    # throws IOException
    @java_hints(buffer="list[int]", offset="int", count="int")
    def write_j3(self, buffer, offset, count):
        self.fileOutputStream.write(buffer, offset, count)
    

    # throws IOException
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(b="int")
    def write_j1_2(self, b):
        self.fileOutputStream.write(b)

    def write(self, *args):
        if len(args) == 1 and True and (args[0] is None or (isinstance(args[0], list) and (len(args[0]) == 0 or not isinstance(args[0][0], (basestring, float))))):
            return AbFileOutputStream.__dict__["write_j1_1"].__get__(self, AbFileOutputStream)(*args)
        if len(args) == 1:
            return AbFileOutputStream.__dict__["write_j1_2"].__get__(self, AbFileOutputStream)(*args)
        implementation = AbFileOutputStream.__dict__.get("write_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbFileOutputStream)(*args)
        return super(AbFileOutputStream, self).write(*args)
# from java.io.FileNotFoundException import FileNotFoundException
# from java.io.FileOutputStream import FileOutputStream
# from java.io.IOException import IOException
# from java.nio.channels.FileChannel import FileChannel
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil


