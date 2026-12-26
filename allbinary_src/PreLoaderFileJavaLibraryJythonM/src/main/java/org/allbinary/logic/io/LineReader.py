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


class LineReader(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "fileName" not in vars(self): self.fileName = None
        if "string" not in vars(self): self.string = None
        self.index = 0
        if "idFile" not in vars(self): self.idFile = None
        if "idData" not in vars(self): self.idData = None
    

    @java_hints(fileName="str")
    def __init__(self, fileName):
        from ab.org.allbinary.logic.io.AbFileInputStream import AbFileInputStream
        LineReader._init_fields(self)
        try:
            bytes = [0] * (100000)
            self.fileName = fileName
            self.idFile = AbFileInputStream(fileName)
            self.idFile.read(bytes)
            self.string = java_new_string(bytes)
        except Exception as e:
            self.logUtil.put("File: " + (fileName if fileName is not None else "null"), self, "LineReader", e)
            if True:
                pass
    

    def hasNext(self):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        try:
            nextIndex = java_index_of(self.string, CommonSeps.getInstance().NEW_LINE, self.index)
            if nextIndex == -1:
                return False
            return True
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "hasNext", e)
            if True:
                pass
            return False
    

    # throws Exception
    def next(self):
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        try:
            nextIndex = java_index_of(self.string, CommonSeps.getInstance().NEW_LINE, self.index)
            if nextIndex == -1:
                raise Exception("next() should have been called first")
            temp = java_substring(self.string, self.index, nextIndex)
            self.index = (_jw if [_jw for _jw in (nextIndex + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            return temp
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, "next", e)
            if True:
                pass
            raise e
# from java.io.DataInputStream import DataInputStream
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings


