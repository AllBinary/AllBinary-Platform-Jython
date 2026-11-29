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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class FileFactory(object):
    SINGLETON = None

    def _init_fields(self):
        if "context" not in vars(self): self.context = None
    

    def __init__(self, context):
        from ab.android.content.Context import Context
        FileFactory._init_fields(self)
        self.context = context
    

    @staticmethod
    def getInstance_j0():
        return FileFactory.SINGLETON
    

    # throws Exception
    def isFile(self, path):
        from ab.java.io.FileNotFoundException import FileNotFoundException
        try:
            self.context.openFileInput(path)
            return True
        except FileNotFoundException as e:
            return False
    

    def getContext(self):
        from ab.android.content.Context import Context
        return self.context
    

    # throws Exception
    def getFile(self, filePath):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        return AbFile.createAbFileFromRawPath(filePath)
    

    # throws Exception
    def getInstance_j2(self, file, childFilePath):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        return AbFile.createAbFileWithChild(file, childFilePath)

    def getInstance(self=None, *args):
        if self is None and not args: return FileFactory.getInstance_j0()
        implementation = FileFactory.__dict__.get("getInstance_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, FileFactory)(*args)
        return super(FileFactory, self).getInstance(*args)
# from java.io.FileNotFoundException import FileNotFoundException
# from android.content.Context import Context
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil


def _FileFactory_SINGLETON():
    from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
    return FileFactory(ResourceUtil.getInstance().getContext())

lazy_static(FileFactory, "SINGLETON", _FileFactory_SINGLETON)

