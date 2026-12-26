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
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BufferedWriterUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.commonLabels = CommonLabels.getInstance()
        self.REMOVING_OLD = "Remove old for overwriting: "

    def __init__(self):
        BufferedWriterUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return BufferedWriterUtil.instance
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(path="str", data="str")
    def overwrite_j2_1(self, path, data):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        abFile = AbFile.createAbFile(path)
        if abFile.exists():
            self.logUtil.putF((self.REMOVING_OLD if self.REMOVING_OLD is not None else "null") + (path if path is not None else "null"), self, self.commonStrings.CREATE)
            abFile.delete()
        else:
            name = AbPathData.getInstance().removeNameFromPath(path)
            abFileDirectory = AbFile.createAbFile(name)
            if abFileDirectory.exists():
                pass
            else:
                stringBuilder = StringMaker()
                self.logUtil.putF(unicode(stringBuilder.append(self.commonStrings.CREATE).append(self.commonLabels.COLON_SEP).append(name)), self, self.commonStrings.CREATE)
                result = abFileDirectory.mkdirs()
                stringBuilder.delete(0, stringBuilder.length())
                self.logUtil.putF(unicode(stringBuilder.append(self.commonLabels.RESULT_).appendboolean(result)), self, self.commonStrings.CREATE)
        self.write(abFile, data)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(abFile="AbFile", data="str")
    def overwrite_j2_2(self, abFile, data):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        if abFile.exists():
            self.logUtil.putF((self.REMOVING_OLD if self.REMOVING_OLD is not None else "null") + (_js if [_js for _js in (abFile.getPath(),)][0] is not None else "null"), self, self.commonStrings.CREATE)
            abFile.delete()
        else:
            name = AbPathData.getInstance().removeNameFromPath(abFile.getAbsolutePath())
            abFileDirectory = AbFile.createAbFile(name)
            if abFileDirectory.exists():
                pass
            else:
                stringBuilder = StringMaker()
                self.logUtil.putF(unicode(stringBuilder.append(self.commonStrings.CREATE).append(self.commonLabels.COLON_SEP).append(name)), self, self.commonStrings.CREATE)
                result = abFileDirectory.mkdirs()
                stringBuilder.delete(0, stringBuilder.length())
                self.logUtil.putF(unicode(stringBuilder.append(self.commonLabels.RESULT_).appendboolean(result)), self, self.commonStrings.CREATE)
        self.write(abFile, data)

    def overwrite(self, *args):
        if len(args) == 2 and True and (args[0] is None or isinstance(args[0], basestring)) and (args[1] is None or isinstance(args[1], basestring)):
            return BufferedWriterUtil.__dict__["overwrite_j2_1"].__get__(self, BufferedWriterUtil)(*args)
        if len(args) == 2:
            return BufferedWriterUtil.__dict__["overwrite_j2_2"].__get__(self, BufferedWriterUtil)(*args)
        implementation = BufferedWriterUtil.__dict__.get("overwrite_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, BufferedWriterUtil)(*args)
        return super(BufferedWriterUtil, self).overwrite(*args)
    

    # throws Exception
    @java_hints(abFile="AbFile", data="str")
    def write(self, abFile, data):
        from ab.java.io.FileWriter import FileWriter
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil
        fileOut = BufferedWriter(FileWriter(AbFileNativeUtil.get(abFile)))
        fileOut.write(data, 0, len(data))
        fileOut.newLine()
        fileOut.flush()
# from java.io.BufferedWriter import BufferedWriter
# from java.io.FileWriter import FileWriter
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings


def _BufferedWriterUtil_instance():
    return BufferedWriterUtil()

lazy_static(BufferedWriterUtil, "instance", _BufferedWriterUtil_instance)

