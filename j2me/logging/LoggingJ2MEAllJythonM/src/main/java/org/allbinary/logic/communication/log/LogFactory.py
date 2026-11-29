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
# package org.allbinary.logic.communication.log

from __future__ import absolute_import, division, print_function, unicode_literals



#ActualPlatform
class LogFactory(object):
    

    @staticmethod
    def getInstanceD():
        from ab.org.allbinary.logic.communication.log.Log import Log
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        stringUtil = StringUtil.getInstance()
        nullUtil = NullUtil.getInstance()
        return Log(stringUtil.EMPTY_STRING, nullUtil.NULL_OBJECT, stringUtil.EMPTY_STRING, nullUtil.NULL_OBJECT)
    

    @staticmethod
    def getInstanceNoF(specialMessage, anyType, exception):
        from ab.org.allbinary.logic.communication.log.Log import Log
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return Log(specialMessage, anyType, StringUtil.getInstance().EMPTY_STRING, exception)
    

    @staticmethod
    def getInstance(specialMessage, anyType, functionName, exception):
        from ab.org.allbinary.logic.communication.log.Log import Log
        return Log(specialMessage, anyType, functionName, exception)
    

    @staticmethod
    def getInstanceF(specialMessage, anyType, functionName):
        from ab.org.allbinary.logic.communication.log.Log import Log
        from ab.org.allbinary.logic.NullUtil import NullUtil
        nullUtil = NullUtil.getInstance()
        return Log(specialMessage, anyType, functionName, nullUtil.NULL_OBJECT)
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.string.StringUtil import StringUtil


