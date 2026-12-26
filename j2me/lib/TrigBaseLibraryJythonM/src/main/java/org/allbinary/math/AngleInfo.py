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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class AngleInfo(object):
    ANGLE = "Angle: "

    def _init_fields(self):
        if "angleIncrementInfo" not in vars(self): self.angleIncrementInfo = None
        self.angle = 0
        self.frameUtil = FrameUtil.getInstance()
    

    @staticmethod
    @java_hints(angleIncrement="int")
    def getInstance(angleIncrement):
        from ab.org.allbinary.math.AngleIncrementInfoFactory import AngleIncrementInfoFactory
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return AngleInfo(AngleIncrementInfoFactory.getInstance().getAt(angleIncrement))
    

    @java_hints(angleIncrementInfo="AngleIncrementInfo")
    def __init__(self, angleIncrementInfo):
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        AngleInfo._init_fields(self)
        self.angleIncrementInfo = angleIncrementInfo
    

    @java_hints(frame="int")
    def adjustAngle(self, frame):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        newAngle = self.angleIncrementInfo.getAngleIncrement() * frame - 90
        self.setAngle(((int(self.frameUtil.adjustAngleToFrameAngle(newAngle)) + 32768) % 65536 - 32768))
    

    def getAngle(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.angle
    

    @java_hints(angle="int")
    def setAngle(self, angle):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        self.angle = angle
    

    def getAngleIncrementInfo(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.angleIncrementInfo
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.jsinterop.annotations.JsMethod import JsMethod
        stringBuffer = StringMaker()
        stringBuffer.append(AngleInfo.ANGLE)
        stringBuffer.appendshort(self.angle)
        stringBuffer.append(CommonSeps.getInstance().SPACE)
        stringBuffer.append(StringUtil.getInstance().toString(self.getAngleIncrementInfo()))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor
from ab.org.allbinary.math.FrameUtil import FrameUtil


