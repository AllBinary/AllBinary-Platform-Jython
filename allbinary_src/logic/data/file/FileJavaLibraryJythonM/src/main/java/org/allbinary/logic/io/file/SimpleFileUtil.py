# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class SimpleFileUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.NULL_WRITER = SimpleFileUtil.nullWriter()
        self.NULL_READER = SimpleFileUtil.nullReader()
        self.commonStrings = CommonStrings.getInstance()
        self.nullUtil = NullUtil.getInstance()
        self.streamUtil = StreamUtil.getInstance()

    def __init__(self):
        SimpleFileUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return SimpleFileUtil.instance
    

    @staticmethod
    def nullOutputStream():
        from ab.java.io.OutputStream import OutputStream
        from ab.org.allbinary.logic.io.NullOutputStream import NullOutputStream
        return NullOutputStream.NULL_OUTPUT_STREAM
    

    @staticmethod
    def nullWriter():
        from ab.java.io.Writer import Writer
        from ab.org.allbinary.logic.io.NullWriter import NullWriter
        return NullWriter.NULL_WRITER
    

    @staticmethod
    def nullReader():
        from ab.java.io.Reader import Reader
        from ab.org.allbinary.logic.io.NullReader import NullReader
        return NullReader.NULL_READER
    

    @java_hints(inputStream="InputStream", max="int", byteArray1="list[int]")
    def loadFileAsList(self, inputStream, max, byteArray1):
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.loadFileAsListReturnLine(inputStream, max, byteArray1, 0)
    

    @java_hints(inputStream="InputStream", max="int", byteArray1="list[int]", includeReturnLine="int")
    def loadFileAsListReturnLine(self, inputStream, max, byteArray1, includeReturnLine):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        stringList = BasicArrayListD()
        if inputStream is None:
            return stringList
        byteArray = self.nullUtil.NULL_BYTE_ARRAY
        try:
            outputStream2 = ByteArrayOutputStream(max)
            byteArray = self.streamUtil.getByteArray(inputStream, outputStream2, byteArray1)
            self.streamUtil.close(inputStream)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.streamUtil.close(inputStream)
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.ADD, e)
        if byteArray is None:
            return stringList
        size = len(byteArray)
        index = 0
        startIndex = 0
        returnLine = 0
        while index < size:
            startIndex = index
            while index < (_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) and byteArray[index] != ord('\n'):
                index = index + 1 if index != 2147483647 else -2147483648
            if includeReturnLine == 0:
                if index > 0 and byteArray[index - 1] == ord('\r'):
                    returnLine = 1
                else:
                    returnLine = 0
            s = java_new_string(byteArray, startIndex, ((_jw if [_jw for _jw in (index + includeReturnLine - returnLine - startIndex,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
            stringList.add(s)
            index = index + 1 if index != 2147483647 else -2147483648
        return stringList
    

    @java_hints(stringArray="list[str]")
    def createStringFromArrayOfStrings(self, stringArray):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringMaker = StringMaker()
        size = len(stringArray)
        for index in range(0, size):
            stringMaker.append(stringArray[index])
        return unicode(stringMaker)
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.InputStream import InputStream
# from java.io.OutputStream import OutputStream
# from java.io.Reader import Reader
# from java.io.Writer import Writer
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.NullOutputStream import NullOutputStream
# from org.allbinary.logic.io.NullReader import NullReader
# from org.allbinary.logic.io.NullWriter import NullWriter
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _SimpleFileUtil_instance():
    return SimpleFileUtil()

lazy_static(SimpleFileUtil, "instance", _SimpleFileUtil_instance)

