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


class StreamUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return StreamUtil.instance
    

    def __init__(self):
        StreamUtil._init_fields(self)
    

    # throws Exception
    @java_hints(inputStream="InputStream", outputStream="OutputStream", buffer="list[int]")
    def get(self, inputStream, outputStream, buffer):
        from ab.java.io.InputStream import InputStream
        from ab.java.io.OutputStream import OutputStream
        len_ = 0
        while True:
            len_ = inputStream.read(buffer, 0, len(buffer))
            if len_ != -1:
                pass
            else:
                break
            outputStream.write(buffer, 0, len_)
        return outputStream
    

    # throws Exception
    @java_hints(inputStream="InputStream", outputStream2="ByteArrayOutputStream", byteArray="list[int]")
    def getByteArray(self, inputStream, outputStream2, byteArray):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.java.io.InputStream import InputStream
        outputStream = outputStream2
        try:
            self.get(inputStream, outputStream, byteArray)
            return outputStream.toByteArray()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            raise e
        finally:
            self.close(outputStream)
    

    @java_hints(closeable="Closeable")
    def close(self, closeable):
        from ab.java.io.Closeable import Closeable
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            if closeable is not None:
                closeable.close()
            return True
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.CLOSE, e)
            return False
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.Closeable import Closeable
# from java.io.InputStream import InputStream
# from java.io.OutputStream import OutputStream
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _StreamUtil_instance():
    return StreamUtil()

lazy_static(StreamUtil, "instance", _StreamUtil_instance)

