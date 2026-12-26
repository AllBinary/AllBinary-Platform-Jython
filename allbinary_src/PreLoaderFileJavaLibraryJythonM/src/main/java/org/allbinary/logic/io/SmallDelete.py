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
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int


class SmallDelete(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "fileName" not in vars(self): self.fileName = None
        if "string" not in vars(self): self.string = None
    

    @java_hints(fileName="str")
    def __init__(self, fileName):
        from ab.org.allbinary.logic.io.file.AbFileSystem import AbFileSystem
        SmallDelete._init_fields(self)
        self.fileName = fileName
        self.string = AbFileSystem.getInstance().readAsString(fileName)
    

    @java_hints(start="str", end="str")
    def deleteAtStart(self, start, end):
        from ab.java.io.DataOutputStream import DataOutputStream
        from ab.java.io.FileOutputStream import FileOutputStream
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            beginIndex = 0
            endIndex = 0
            beginIndex = self.string.find(start)
            endIndex = self.string.find(end)
            if endIndex > beginIndex and beginIndex >= 0 and endIndex >= 0 and beginIndex < 10 and endIndex < 525:
                text = java_substring(self.string, endIndex, len(self.string))
                idFile = FileOutputStream(self.fileName)
                idOutData = DataOutputStream(idFile)
                idOutData.writeBytes(text)
                return True
            return False
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().IDLOGGING):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "deleteAtStart", e)
            return False
    

    @java_hints(start="str", end="str", newText="str")
    def deleteBetween(self, start, end, newText):
        from ab.java.io.DataOutputStream import DataOutputStream
        from ab.java.io.FileOutputStream import FileOutputStream
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        try:
            beginIndex = 0
            endIndex = 0
            beginIndex = self.string.find(start)
            endIndex = self.string.find(end)
            if endIndex > beginIndex and beginIndex >= 0 and endIndex >= 0 and beginIndex < 50 and endIndex < 425:
                newStart = java_substring(self.string, 0, beginIndex)
                text = java_substring(self.string, (_jw if [_jw for _jw in (endIndex + len(end),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), len(self.string))
                idFile = FileOutputStream(self.fileName)
                idOutData = DataOutputStream(idFile)
                idOutData.writeBytes((newStart if newStart is not None else "null") + (newText if newText is not None else "null") + (text if text is not None else "null"))
                return True
            return False
        except Exception as e:
            if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().IDLOGGING):
                self.logUtil.put(self.commonStrings.EXCEPTION, self, "deleteAtStart", e)
            return False
# from java.io.DataOutputStream import DataOutputStream
# from java.io.FileOutputStream import FileOutputStream
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.file.AbFileSystem import AbFileSystem
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


