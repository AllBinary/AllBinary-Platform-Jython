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
# package org.allbinary.logic.java.bool

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class BooleanUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        self.tsUtil = TsUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return BooleanUtil.instance
    

    def __init__(self):
        BooleanUtil._init_fields(self)
    

    # throws Exception
    def getFromString(self, booleanString):
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        stringValidationUtil = StringValidationUtil.getInstance()
        booleanFactory = BooleanFactory.getInstance()
        if stringValidationUtil.isEmpty(booleanString):
            return False
        booleanStringLowerCase = booleanString.lower()
        if ((booleanStringLowerCase > booleanFactory.TRUE_STRING) - (booleanStringLowerCase < booleanFactory.TRUE_STRING)) == 0:
            return True
        elif ((booleanStringLowerCase > booleanFactory.FALSE_STRING) - (booleanStringLowerCase < booleanFactory.FALSE_STRING)) == 0:
            return False
        else:
            raise Exception("Invalid booleanString - Must be true or false")
    

    # throws Exception
    def isStringBoolean(self, booleanString):
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        booleanFactory = BooleanFactory.getInstance()
        booleanStringLowerCase = booleanString.lower()
        if ((booleanStringLowerCase > booleanFactory.TRUE_STRING) - (booleanStringLowerCase < booleanFactory.TRUE_STRING)) == 0 or ((booleanStringLowerCase > booleanFactory.FALSE_STRING) - (booleanStringLowerCase < booleanFactory.FALSE_STRING)) == 0:
            return True
        return False
    

    def toStringFromBooleanArray(self, booleanArray):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringMaker = StringMaker()
        size = len(booleanArray)
        for index in range(0, size):
            stringMaker.appendboolean(booleanArray[index])
        return unicode(stringMaker)
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil


def _BooleanUtil_instance():
    return BooleanUtil()

lazy_static(BooleanUtil, "instance", _BooleanUtil_instance)

