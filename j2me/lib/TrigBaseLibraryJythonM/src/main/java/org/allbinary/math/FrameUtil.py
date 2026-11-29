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

from ab.java.lang.JavaRuntimeStatic import java_divide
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
    

    def getFrameForAngle(self, angle, angleIncrement):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return int(self.adjustAngleToFrameAngle(angle) / angleIncrement)
    

    def getFrameAngle(self, frame, angleIncrement):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        frameAngle = angleIncrement * frame - 90
        return self.adjustAngleToFrameAngle(frameAngle)
    

    def adjustAngleToFrameAngle(self, currentAngle):
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.jsinterop.annotations.JsMethod import JsMethod
        angleFactory = AngleFactory.getInstance()
        if currentAngle > 359:
            currentAngle = (currentAngle - angleFactory.TOTAL_ANGLE)
            while currentAngle > 359:
                currentAngle = (currentAngle - angleFactory.TOTAL_ANGLE)
        if currentAngle < 0:
            currentAngle = (currentAngle + angleFactory.TOTAL_ANGLE)
            while currentAngle < 0:
                currentAngle = (currentAngle + angleFactory.TOTAL_ANGLE)
        return currentAngle
# from jsinterop.annotations.JsType import JsType
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor


def _FrameUtil_instance():
    return FrameUtil()

lazy_static(FrameUtil, "instance", _FrameUtil_instance)

