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
# package org.allbinary.math

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class AngleIncrementInfo(object):
    INCREMENT = "Inc: "

    def _init_fields(self):
        if "angleIncrement" not in vars(self): self.angleIncrement = 0
        if "DOWN_FRAME" not in vars(self): self.DOWN_FRAME = None
        if "UP_FRAME" not in vars(self): self.UP_FRAME = None
        if "LEFT_FRAME" not in vars(self): self.LEFT_FRAME = None
        if "RIGHT_FRAME" not in vars(self): self.RIGHT_FRAME = None
        self.frameUtil = FrameUtil.getInstance()
    

    @java_hints(angleIncrement="int")
    def __init__(self, angleIncrement):
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        AngleIncrementInfo._init_fields(self)
        self.angleIncrement = angleIncrement
        angleFactory = AngleFactory.getInstance()
        smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
        self.DOWN_FRAME = smallIntegerSingletonFactory.getAt(java_divide(angleFactory.DOWN.getValue(), self.angleIncrement))
        self.UP_FRAME = smallIntegerSingletonFactory.getAt(int(angleFactory.UP.getValue()))
        self.LEFT_FRAME = smallIntegerSingletonFactory.getAt(java_divide(angleFactory.LEFT.getValue(), self.angleIncrement))
        self.RIGHT_FRAME = smallIntegerSingletonFactory.getAt(java_divide(angleFactory.RIGHT.getValue(), self.angleIncrement))
    

    @java_hints(frame="int")
    def getFrameAngle(self, frame):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.frameUtil.getFrameAngle(frame, self.angleIncrement)
    

    def getAngleIncrement(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.angleIncrement
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return unicode(StringMaker().append(AngleIncrementInfo.INCREMENT).appendshort(self.angleIncrement))

    def __str__(self):
        return self.toString()
    

    @java_hints(angle="int")
    def getClosestGeneralDirection(self, angle):
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.jsinterop.annotations.JsMethod import JsMethod
        closestDirection = SmallIntegerSingletonFactory.getInstance().getAt(360)
        if (_jw if [_jw for _jw in (int(self.UP_FRAME) - angle,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) < (_jw if [_jw for _jw in (int(closestDirection) - angle,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            closestDirection = self.UP_FRAME
        if (_jw if [_jw for _jw in (int(self.DOWN_FRAME) - angle,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) < (_jw if [_jw for _jw in (int(closestDirection) - angle,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            closestDirection = self.DOWN_FRAME
        if (_jw if [_jw for _jw in (int(self.LEFT_FRAME) - angle,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) < (_jw if [_jw for _jw in (int(closestDirection) - angle,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            closestDirection = self.LEFT_FRAME
        if (_jw if [_jw for _jw in (int(self.RIGHT_FRAME) - angle,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) < (_jw if [_jw for _jw in (int(closestDirection) - angle,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            closestDirection = self.RIGHT_FRAME
        return int(closestDirection)
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from jsinterop.annotations.JsProperty import JsProperty
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor
from ab.org.allbinary.math.FrameUtil import FrameUtil


