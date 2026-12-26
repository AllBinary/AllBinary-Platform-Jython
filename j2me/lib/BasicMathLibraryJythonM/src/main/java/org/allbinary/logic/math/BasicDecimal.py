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
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicDecimal(object):
    ZERO_BIGDECIMAL = None

    def _init_fields(self):
        if "units" not in vars(self): self.units = 0
        if "scaled" not in vars(self): self.scaled = 0
        self.factor = ScaleFactorFactory.getInstance().DEFAULT_SCALE_FACTOR
        self.factorValue = ScaleFactorFactory.getInstance().DEFAULT_SCALE_VALUE
    

    @staticmethod
    @java_hints(bigDecimal="BasicDecimal")
    def createBigDecimal(bigDecimal):
        return BasicDecimal(bigDecimal.getUnscaled())
    

    @java_hints(units="long")
    def __init__(self, units):
        BasicDecimal._init_fields(self)
        self.units = units
        self.updateScaled()
    

    @java_hints(value="int")
    def setint(self, value):
        self.units = value
        self.updateScaled()
    

    @java_hints(value="long")
    def setlong(self, value):
        self.units = value
        self.updateScaled()
    

    @java_hints(bigDecimal="BasicDecimal")
    def set(self, bigDecimal):
        self.units = bigDecimal.getUnscaled()
        self.updateScaled()
    

    @java_hints(value="int")
    def addint(self, value):
        self.units = (_jw if [_jw for _jw in (self.units + value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        self.updateScaled()
    

    @java_hints(value="long")
    def addlong(self, value):
        self.units = (_jw if [_jw for _jw in (self.units + value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        self.updateScaled()
    

    @java_hints(bigDecimal="BasicDecimal")
    def add(self, bigDecimal):
        self.units = (_jw if [_jw for _jw in (self.units + bigDecimal.getUnscaled(),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        self.updateScaled()
    

    @java_hints(value="int")
    def subtractint(self, value):
        self.units = (_jw if [_jw for _jw in (self.units - value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        self.updateScaled()
    

    @java_hints(value="long")
    def subtractlong(self, value):
        self.units = (_jw if [_jw for _jw in (self.units - value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        self.updateScaled()
    

    @java_hints(bigDecimal="BasicDecimal")
    def subtract(self, bigDecimal):
        self.units = (_jw if [_jw for _jw in (self.units - bigDecimal.getUnscaled(),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        self.updateScaled()
    

    @java_hints(value="int")
    def multiplyint(self, value):
        self.units = (_jw if [_jw for _jw in (self.units * value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        self.updateScaled()
    

    @java_hints(value="long")
    def multiplylong(self, value):
        self.units = (_jw if [_jw for _jw in (self.units * value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        self.updateScaled()
    

    @java_hints(bigDecimal="BasicDecimal")
    def multiply(self, bigDecimal):
        self.units = (_jw if [_jw for _jw in (self.units * bigDecimal.getUnscaled(),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
        self.updateScaled()
    

    @java_hints(value="int")
    def divideint(self, value):
        self.units = java_ldiv(self.units, value)
        self.updateScaled()
    

    @java_hints(value="long")
    def dividelong(self, value):
        self.units = java_ldiv(self.units, value)
        self.updateScaled()
    

    @java_hints(bigDecimal="BasicDecimal")
    def divide(self, bigDecimal):
        self.units = java_ldiv(self.units, bigDecimal.getUnscaled())
        self.updateScaled()
    

    def getUnscaled(self):
        return self.units
    

    def updateScaled(self):
        self.scaled = (_jw if [_jw for _jw in ((java_ldiv(self.units, self.factorValue)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    def getScaled(self):
        return self.scaled
    

    def toString(self):
        return unicode(self.units)

    def __str__(self):
        return self.toString()
    

    def getScaledFactor(self):
        return self.factor
    

    def getScaledFactorValue(self):
        return self.factorValue
from ab.org.allbinary.logic.math.ScaleFactorFactory import ScaleFactorFactory


def _BasicDecimal_ZERO_BIGDECIMAL():
    return BasicDecimal(0)

lazy_static(BasicDecimal, "ZERO_BIGDECIMAL", _BasicDecimal_ZERO_BIGDECIMAL)

