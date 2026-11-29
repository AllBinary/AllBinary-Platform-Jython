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
        stringBuffer.append("Memory: Free: ")
        stringBuffer.appendlong(int(Runtime.getRuntime().freeMemory()))
        stringBuffer.append(" Max: ")
        stringBuffer.appendlong(int(Runtime.getRuntime().maxMemory()))
        stringBuffer.append(" Total: ")
        stringBuffer.appendlong(int(Runtime.getRuntime().totalMemory()))
        return unicode(stringBuffer)
# from org.allbinary.logic.string.StringMaker import StringMaker


