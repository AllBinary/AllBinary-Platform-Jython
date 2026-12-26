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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class FileLockUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return FileLockUtil.instance
    

    def __init__(self):
        FileLockUtil._init_fields(self)
    

    # throws Exception
    @java_hints(vector="BasicArrayList", isReturnOnFailure="bool")
    def getAll(self, vector, isReturnOnFailure):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        fileLockVector = BasicArrayListD()
        size = vector.size()
        for index in range(0, size):
            file = vector.get(index)
            fileLock = (getattr(self, "getLock_j1_1", self.getLock) if type(self).__name__ == "FileLockUtil" else self.getLock)(file)
            if fileLock is not None:
                self.logUtil.putF("File Lock Obtained: " + (_js if [_js for _js in (file.getAbsolutePath(),)][0] is not None else "null"), self, "getAll")
                fileLockVector.add(fileLock)
            elif isReturnOnFailure:
                self.logUtil.putF("Total Locks Obtained: " + unicode(fileLockVector.size()), self, "getAll")
                return fileLockVector
        self.logUtil.putF("Total Locks Obtained: " + unicode(fileLockVector.size()), self, "getAll")
        return fileLockVector
    

    # throws Exception
    @java_hints(vector="BasicArrayList")
    def getAllPossible(self, vector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.getAll(vector, False)
    

    # throws Exception
    @java_hints(vector="BasicArrayList")
    def getAllOrNone(self, vector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        fileLockVector = self.getAll(vector, True)
        if vector.size() != fileLockVector.size():
            return BasicArrayListD()
        else:
            return fileLockVector
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(file="AbFile")
    def getLock_j1_1(self, file):
        from ab.org.allbinary.logic.io.AbFileOutputStream import AbFileOutputStream
        try:
            return (getattr(self, "getLock_j1_2", self.getLock) if type(self).__name__ == "FileLockUtil" else self.getLock)(AbFileOutputStream.createFromAbFileAppend(file, True))
        except Exception as e:
            self.logUtil.put("Exception returns null", self, "getLock", e)
            return None
        finally:
            pass
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(fileOutputStream="AbFileOutputStream")
    def getLock_j1_2(self, fileOutputStream):
        from ab.org.allbinary.logic.io.AbFileOutputStream import AbFileOutputStream
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        try:
            fileLock = (getattr(self, "getLock_j1_3", self.getLock) if type(self).__name__ == "FileLockUtil" else self.getLock)(fileOutputStream.getChannel())
            return fileLock
        except Exception as e:
            self.logUtil.put("Exception returns null", self, "getLock", e)
            return None
        finally:
            self.logUtil.putF("Finally - Closing FileOutputStream", self, "getLock")
            StreamUtil.getInstance().close(fileOutputStream)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(fileChannel="FileChannel")
    def getLock_j1_3(self, fileChannel):
        try:
            fileLock = fileChannel.tryLock()
            return fileLock
        except Exception as e:
            self.logUtil.put("Exception returns null", self, "getLock", e)
            return None
        finally:
            self.logUtil.putF("Finally - Closing FileChannel", self, "getLock")
            fileChannel.close()

    def getLock(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "AbFile" for base in type(args[0]).__mro__)):
            return FileLockUtil.__dict__["getLock_j1_1"].__get__(self, FileLockUtil)(*args)
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "AbFileOutputStream" for base in type(args[0]).__mro__)):
            return FileLockUtil.__dict__["getLock_j1_2"].__get__(self, FileLockUtil)(*args)
        if len(args) == 1:
            return FileLockUtil.__dict__["getLock_j1_3"].__get__(self, FileLockUtil)(*args)
        implementation = FileLockUtil.__dict__.get("getLock_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, FileLockUtil)(*args)
        return super(FileLockUtil, self).getLock(*args)
# from java.nio.channels.FileChannel import FileChannel
# from java.nio.channels.FileLock import FileLock
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.AbFileOutputStream import AbFileOutputStream
# from org.allbinary.logic.io.StreamUtil import StreamUtil


def _FileLockUtil_instance():
    return FileLockUtil()

lazy_static(FileLockUtil, "instance", _FileLockUtil_instance)

