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
# package org.allbinary.logic.math

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_divide


class PrimitiveLongUtil(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "powerOfTen" not in vars(self): self.powerOfTen = 0
        if "maxValue" not in vars(self): self.maxValue = 0
        if "maxDigits" not in vars(self): self.maxDigits = 0
        if "charArray" not in vars(self): self.charArray = None
        if "currentTotalDigits" not in vars(self): self.currentTotalDigits = 0
        self.primitiveLongSingleton = PrimitiveLongSingleton.getInstance()
    

    @staticmethod
    def createPowerOfTen(powerOfTen):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        primitiveLongUtil = PrimitiveLongUtil(powerOfTen, NullUtil.getInstance().NULL_OBJECT)
        if powerOfTen % 10 != 0:
            logUtil = LogUtil.getInstance()
            commonStrings = CommonStrings.getInstance()
            logUtil.put(commonStrings.EXCEPTION, primitiveLongUtil, commonStrings.CONSTRUCTOR, Exception("Max must be power of 10"))
        return primitiveLongUtil
    

    def __init__(self, powerOfTen, unused):
        from ab.org.allbinary.logic.math.MathUtil import MathUtil
        PrimitiveLongUtil._init_fields(self)
        self.maxDigits = MathUtil.getInstance().getTotalDigits(powerOfTen)
        self.powerOfTen = powerOfTen
        self.maxValue = (powerOfTen * 10) - 1
        self.charArray = ['\0'] * (self.maxDigits)
    

    def getCharArray(self, value):
        if value < 10:
            self.setCurrentTotalDigits(1)
            return self.primitiveLongSingleton.NUMBER_CHAR_ARRAYS[value]
        if value > self.maxValue:
            self.setCurrentTotalDigits(3)
            return self.primitiveLongSingleton.UNK
        index = 0
        div = self.powerOfTen
        lastValue = 0
        while div >= 1:
            digit = int((value - lastValue) / div)
            if digit >= 0 and digit < 10:
                if digit == 0 and index == 0:
                    pass
                else:
                    index = index + 1
                    self.charArray[(index - 1)] = self.primitiveLongSingleton.NUMBER_CHAR_ARRAY[digit]
                lastValue += digit * div
            div = int(div / 10)
        self.setCurrentTotalDigits(index)
        return self.charArray
    

    def setCurrentTotalDigits(self, currentTotalDigits):
        self.currentTotalDigits = currentTotalDigits
    

    def getCurrentTotalDigits(self):
        return self.currentTotalDigits
    

    def getMaxDigits(self):
        return self.maxDigits
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.logic.math.PrimitiveLongSingleton import PrimitiveLongSingleton


