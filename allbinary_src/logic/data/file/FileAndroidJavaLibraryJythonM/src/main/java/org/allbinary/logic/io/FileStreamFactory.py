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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class FileStreamFactory(object):
    SINGLETON = None

    def _init_fields(self):
        if "context" not in vars(self): self.context = None
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if FileStreamFactory.SINGLETON is NullUtil.getInstance().NULL_OBJECT:
            FileStreamFactory.SINGLETON = FileStreamFactory(ResourceUtil.getInstance().getContext())
        return FileStreamFactory.SINGLETON
    

    @java_hints(context="Context")
    def __init__(self, context):
        from ab.android.content.Context import Context
        FileStreamFactory._init_fields(self)
        self.context = context
    

    # throws Exception
    @java_hints(path="str", fileName="str")
    def getFileInputStreamInstance(self, path, fileName):
        from ab.org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
        return AbFileInputStream(self.getContext().openFileInput(fileName))
    

    # throws Exception
    @java_hints(path="str", fileName="str")
    def getFileOutputStreamInstance(self, path, fileName):
        from ab.org.allbinary.logic.io.AbFileOutputStream import AbFileOutputStream
        from ab.android.content.Context import Context
        context = self.getContext()
        context.deleteFile(fileName)
        return AbFileOutputStream(context.openFileOutput(fileName, 0))
    

    # throws Exception
    @java_hints(path="str", fileName="str")
    def delete(self, path, fileName):
        self.getContext().deleteFile(fileName)
    

    def getContext(self):
        from ab.android.content.Context import Context
        return self.context
# from android.content.Context import Context
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.logic.NullUtil import NullUtil


def _FileStreamFactory_SINGLETON():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(FileStreamFactory, "SINGLETON", _FileStreamFactory_SINGLETON)

