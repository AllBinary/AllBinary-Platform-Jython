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



#NoPlatform
class PreLogUtil(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    def put(specialMessage, anyType, functionName):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        PreLogUtil.putOE(specialMessage, anyType, functionName, NullUtil.getInstance().NULL_OBJECT)
    

    @staticmethod
    def putOE(specialMessage, anyType, functionName, exception):
        raise RuntimeError()
    

    @staticmethod
    def putSE(specialMessage, className, functionName, exception):
        raise RuntimeError()
# from org.allbinary.logic.NullUtil import NullUtil


