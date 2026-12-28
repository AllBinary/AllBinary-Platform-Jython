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
# package org.allbinary.logic.io.file

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints
from ab.java.lang.JavaRuntimeStatic import java_mixed_overload

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class FileFactory(object):
    instance = None
    

    @staticmethod
    def getInstance_j0():
        return FileFactory.instance
    

    # throws Exception
    @java_hints(filePath="str")
    def getInstance_j1(self, filePath):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        return AbFile.createAbFileFromRawPath(filePath)
    

    # throws Exception
    @java_hints(file="AbFile", childFilePath="str")
    def getInstance_j2(self, file, childFilePath):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        return AbFile.createAbFileWithChild(file, childFilePath)

    @java_mixed_overload
    def getInstance(self=None, *args):
        if self is None and not args: return FileFactory.getInstance_j0()
        implementation = FileFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, FileFactory)(*args)
        return super(FileFactory, self).getInstance(*args)
    

    # throws Exception
    @java_hints(path="str")
    def isFile(self, path):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        file = AbFile.createAbFile(path)
        if file.exists():
            return True
        else:
            return False


def _FileFactory_instance():
    return FileFactory()

lazy_static(FileFactory, "instance", _FileFactory_instance)

