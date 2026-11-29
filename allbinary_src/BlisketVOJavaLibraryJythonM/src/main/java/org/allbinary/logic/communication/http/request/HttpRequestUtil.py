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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class HttpRequestUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return HttpRequestUtil.instance
    

    def __init__(self):
        pass
    

    def getLastSeparatorIndex(self, requestPath):
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        beginIndex = requestPath.rfind(AbPathData.getInstance().SEPARATOR)
        if beginIndex < 0:
            beginIndex = requestPath.rfind("\\")
        return beginIndex
    

    # throws Exception
    def generateFileName(self, requestPath):
        beginIndex = self.getLastSeparatorIndex(requestPath)
        if beginIndex < 0:
            return requestPath
        else:
            return requestPath[beginIndex + 1:]
# from org.allbinary.logic.io.path.AbPathData import AbPathData


def _HttpRequestUtil_instance():
    return HttpRequestUtil()

lazy_static(HttpRequestUtil, "instance", _HttpRequestUtil_instance)

