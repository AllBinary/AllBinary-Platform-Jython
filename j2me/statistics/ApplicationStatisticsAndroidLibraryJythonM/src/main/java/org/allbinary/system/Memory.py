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
# package org.allbinary.system

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.Runtime import Runtime


#ActualPlatform
class Memory(object):
    

    @staticmethod
    def getInfo():
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        maxUtilizedMemoryAvailable = Runtime.getRuntime().maxMemory()
        memoryUsed = Runtime.getRuntime().totalMemory()
        stringBuffer.append("APK Memory: Available: ")
        stringBuffer.appendlong(maxUtilizedMemoryAvailable)
        stringBuffer.append("/")
        stringBuffer.appendlong(int(Runtime.getRuntime().maxMemory()))
        stringBuffer.append(" Used: ")
        stringBuffer.appendlong(memoryUsed)
        stringBuffer.append(" Free: ")
        stringBuffer.appendlong(maxUtilizedMemoryAvailable - memoryUsed)
        stringBuffer.append("/")
        stringBuffer.appendlong(int(Runtime.getRuntime().maxMemory() - memoryUsed))
        return unicode(stringBuffer)
# from org.allbinary.logic.string.StringMaker import StringMaker


