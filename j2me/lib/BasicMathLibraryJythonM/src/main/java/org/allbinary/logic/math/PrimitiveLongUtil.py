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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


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
    @java_hints(powerOfTen="int")
    def createPowerOfTen(powerOfTen):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        primitiveLongUtil = PrimitiveLongUtil(powerOfTen, NullUtil.getInstance().NULL_OBJECT)
        if (powerOfTen % 10 if powerOfTen >= 0 else -(-powerOfTen % 10)) != 0:
            logUtil = LogUtil.getInstance()
            commonStrings = CommonStrings.getInstance()
            logUtil.put(commonStrings.EXCEPTION, primitiveLongUtil, commonStrings.CONSTRUCTOR, Exception("Max must be power of 10"))
        return primitiveLongUtil
    

    @java_hints(powerOfTen="int", unused="object")
    def __init__(self, powerOfTen, unused):
        from ab.org.allbinary.logic.math.MathUtil import MathUtil
        PrimitiveLongUtil._init_fields(self)
        self.maxDigits = MathUtil.getInstance().getTotalDigits(powerOfTen)
        self.powerOfTen = powerOfTen
        self.maxValue = (_jw if [_jw for _jw in ((powerOfTen * 10) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.charArray = ['\0'] * (self.maxDigits)
    

    @java_hints(value="int")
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
            digit = java_idiv(((_jw if [_jw for _jw in (value - lastValue,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)), div)
            if digit >= 0 and digit < 10:
                if digit == 0 and index == 0:
                    pass
                else:
                    self.charArray[([index for index in (index + 1,)][0] - 1 if index < 1073741823 else ([index for index in (index + 1,)][0] - 1 if index != 2147483647 else [index for index in (-2147483648,)][0] + 4294967295))] = self.primitiveLongSingleton.NUMBER_CHAR_ARRAY[digit]
                lastValue = (_jw if [_jw for _jw in (lastValue + digit * div,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            div = java_idiv(div, 10)
        self.setCurrentTotalDigits(index)
        return self.charArray
    

    @java_hints(currentTotalDigits="int")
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


