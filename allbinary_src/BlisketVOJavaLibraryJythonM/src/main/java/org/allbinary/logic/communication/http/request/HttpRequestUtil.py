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
# package org.allbinary.logic.communication.http.request

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class HttpRequestUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return HttpRequestUtil.instance
    

    def __init__(self):
        pass
    

    @java_hints(requestPath="str")
    def getLastSeparatorIndex(self, requestPath):
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        beginIndex = requestPath.rfind(AbPathData.getInstance().SEPARATOR)
        if beginIndex < 0:
            beginIndex = requestPath.rfind("\\")
        return beginIndex
    

    # throws Exception
    @java_hints(requestPath="str")
    def generateFileName(self, requestPath):
        beginIndex = self.getLastSeparatorIndex(requestPath)
        if beginIndex < 0:
            return requestPath
        else:
            return java_substring(requestPath, (_jw if [_jw for _jw in (beginIndex + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
# from org.allbinary.logic.io.path.AbPathData import AbPathData


def _HttpRequestUtil_instance():
    return HttpRequestUtil()

lazy_static(HttpRequestUtil, "instance", _HttpRequestUtil_instance)

