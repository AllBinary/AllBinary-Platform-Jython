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
from ab.java.lang.JavaRuntimeStatic import java_mixed_overload

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class DataOutputStreamFactory(object):
    instance = None
    

    @staticmethod
    def getInstance_j0():
        return DataOutputStreamFactory.instance
    

    # throws Exception
    @java_hints(file="AbFile")
    def getInstanceForAbFile(self, file):
        from ab.org.allbinary.logic.io.AbFileOutputStream import AbFileOutputStream
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        idFileOutputStream = AbFileOutputStream.createFromAbFile(file)
        idOutData = AbDataOutputStream(idFileOutputStream)
        return idOutData
    

    # throws Exception
    @java_hints(filePath="str", fileName="str")
    def getInstance_j2(self, filePath, fileName):
        from ab.org.allbinary.logic.io.FileStreamFactory import FileStreamFactory
        from ab.org.allbinary.logic.io.AbDataOutputStream import AbDataOutputStream
        fileStreamFactory = FileStreamFactory.getInstance()
        fileOutputStream = fileStreamFactory.getFileOutputStreamInstance(filePath, fileName)
        idOutData = AbDataOutputStream(fileOutputStream)
        return idOutData

    @java_mixed_overload
    def getInstance(self=None, *args):
        if self is None and not args: return DataOutputStreamFactory.getInstance_j0()
        implementation = DataOutputStreamFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, DataOutputStreamFactory)(*args)
        return super(DataOutputStreamFactory, self).getInstance(*args)
# from org.allbinary.logic.io.file.AbFile import AbFile


def _DataOutputStreamFactory_instance():
    return DataOutputStreamFactory()

lazy_static(DataOutputStreamFactory, "instance", _DataOutputStreamFactory_instance)

