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
# package org.allbinary.data.resource

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.ClassLoader import ClassLoader
from ab.java.lang.JavaRuntimeStatic import lazy_static


#J2SE - PC
class ResourceUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.logUtil = LogUtil.getInstance()
        self.path = StringUtil.getInstance().EMPTY_STRING
        self.ext = StringUtil.getInstance().EMPTY_STRING
    

    @staticmethod
    def getInstance():
        return ResourceUtil.instance
    

    def __init__(self):
        ResourceUtil._init_fields(self)
    

    @java_hints(path="str", ext="str")
    def setLoadingPaths(self, path, ext):
        self.path = path
        self.ext = ext
    

    @java_hints(classLoader="ClassLoader")
    def setClassLoader(self, classLoader):
        pass
    

    # throws Exception
    @java_hints(resource="str")
    def getResourceAsStream(self, resource):
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        inputStream = self.getResourceAsStreamAtStart(resource, 2)
        if inputStream is None:
            inputStream = self.getResourceAsStreamAtStart(resource, 1)
            if inputStream is None:
                raise Exception(unicode(StringMaker().append("Unable to obtain: ").append(resource)))
        return inputStream
    

    # throws Exception
    @java_hints(resource="str", startIndex="int")
    def getResourceAsStreamAtStart(self, resource, startIndex):
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.java.io.FileInputStream import FileInputStream
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        inputStream = FileInputStream(unicode(StringMaker().append(self.path).append(resource).append(self.ext)))
        if inputStream is not None:
            byteArray = [0] * (inputStream.available())
            StreamUtil.getInstance().getByteArray(inputStream, ByteArrayOutputStream(), byteArray)
            return ByteArrayInputStream(byteArray)
        return inputStream
    

    @java_hints(resource="str", value="int")
    def addResource(self, resource, value):
        pass
# from java.io.ByteArrayInputStream import ByteArrayInputStream
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.FileInputStream import FileInputStream
# from java.io.InputStream import InputStream
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


def _ResourceUtil_instance():
    return ResourceUtil()

lazy_static(ResourceUtil, "instance", _ResourceUtil_instance)

