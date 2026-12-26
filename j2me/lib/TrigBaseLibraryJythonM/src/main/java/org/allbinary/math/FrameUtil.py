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
from ab.java.lang.JavaRuntimeStatic import lazy_static


class FrameUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return FrameUtil.instance
    

    def __init__(self):
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        pass
    

    @java_hints(angle="int", angleIncrement="int")
    def getFrameForAngle(self, angle, angleIncrement):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return java_idiv(self.adjustAngleToFrameAngle(angle), angleIncrement)
    

    @java_hints(frame="int", angleIncrement="int")
    def getFrameAngle(self, frame, angleIncrement):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        frameAngle = (_jw if [_jw for _jw in (angleIncrement * frame - 90,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        return self.adjustAngleToFrameAngle(frameAngle)
    

    @java_hints(currentAngle="int")
    def adjustAngleToFrameAngle(self, currentAngle):
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.jsinterop.annotations.JsMethod import JsMethod
        angleFactory = AngleFactory.getInstance()
        if currentAngle > 359:
            currentAngle = ((_jw if [_jw for _jw in (currentAngle - angleFactory.TOTAL_ANGLE,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            while currentAngle > 359:
                currentAngle = ((_jw if [_jw for _jw in (currentAngle - angleFactory.TOTAL_ANGLE,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        if currentAngle < 0:
            currentAngle = ((_jw if [_jw for _jw in (currentAngle + angleFactory.TOTAL_ANGLE,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            while currentAngle < 0:
                currentAngle = ((_jw if [_jw for _jw in (currentAngle + angleFactory.TOTAL_ANGLE,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        return currentAngle
# from jsinterop.annotations.JsType import JsType
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor


def _FrameUtil_instance():
    return FrameUtil()

lazy_static(FrameUtil, "instance", _FrameUtil_instance)

