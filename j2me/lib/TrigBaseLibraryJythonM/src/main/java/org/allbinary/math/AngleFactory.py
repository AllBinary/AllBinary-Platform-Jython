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
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AngleFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.TOTAL_ANGLE = 360
        self.QUARTER_TOTAL_ANGLE = 90
        self.angleArray = [None] * (self.TOTAL_ANGLE)
        self.NEGATIVE_ONE = ((int(-1) + 32768) % 65536 - 32768)
        self.NOT_ANGLE = NamedAngle(self.NEGATIVE_ONE, CommonStrings.getInstance().EMPTY)
        if "DOWN" not in vars(self): self.DOWN = None
        if "UP" not in vars(self): self.UP = None
        if "LEFT" not in vars(self): self.LEFT = None
        if "RIGHT" not in vars(self): self.RIGHT = None
        self.frameUtil = FrameUtil.getInstance()
    

    @staticmethod
    def getInstance():
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return AngleFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.math.NamedAngle import NamedAngle
        from ab.org.allbinary.math.Angle import Angle
        from ab.org.allbinary.math.NamedAngle import NamedAngle
        from ab.org.allbinary.math.Angle import Angle
        from ab.org.allbinary.math.NamedAngle import NamedAngle
        from ab.org.allbinary.math.Angle import Angle
        from ab.org.allbinary.math.NamedAngle import NamedAngle
        from ab.org.allbinary.math.Angle import Angle
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        from ab.jsinterop.annotations.JsConstructor import JsConstructor
        AngleFactory._init_fields(self)
        commonPhoneStrings = CommonPhoneStrings.getInstance()
        total = ((int(len(self.angleArray)) + 32768) % 65536 - 32768)
        self.UP = NamedAngle(((int(0) + 32768) % 65536 - 32768), commonPhoneStrings.UP)
        self.angleArray[0] = self.UP
        for index in range(1, 90):
            self.angleArray.__setitem__(index, Angle(((int(index) + 32768) % 65536 - 32768)))
        self.RIGHT = NamedAngle(((int(90) + 32768) % 65536 - 32768), commonPhoneStrings.RIGHT)
        self.angleArray[90] = self.RIGHT
        for index in range(91, 180):
            self.angleArray.__setitem__(index, Angle(((int(index) + 32768) % 65536 - 32768)))
        self.DOWN = NamedAngle(((int(180) + 32768) % 65536 - 32768), commonPhoneStrings.DOWN)
        self.angleArray[180] = self.DOWN
        for index in range(181, 270):
            self.angleArray.__setitem__(index, Angle(((int(index) + 32768) % 65536 - 32768)))
        self.LEFT = NamedAngle(((int(270) + 32768) % 65536 - 32768), commonPhoneStrings.LEFT)
        self.angleArray[270] = self.LEFT
        for index in range(271, total):
            self.angleArray.__setitem__(index, Angle(((int(index) + 32768) % 65536 - 32768)))
    

    @java_hints(index="int")
    def getAt(self, index):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        adjustedIndex = int(self.frameUtil.adjustAngleToFrameAngle(index))
        return self.angleArray[adjustedIndex]
    

    @java_hints(angle="int")
    def getClosestDirection(self, angle):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        if (angle >= 315 and angle < 360) or (angle >= 0 and angle < 45):
            return self.UP
        elif angle >= 45 and angle < 135:
            return self.RIGHT
        elif angle >= 135 and angle < 225:
            return self.DOWN
        elif angle >= 225 and angle < 315:
            return self.LEFT
        raise RuntimeError()
    

    def getGeneralDirection(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        return self.NOT_ANGLE
    

    @staticmethod
    @java_hints(args="list[str]")
    def main(args):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.jsinterop.annotations.JsMethod import JsMethod
        stringMaker = StringMaker()
        angleFactory = AngleFactory.getInstance()
        for index in range(0, 360):
            stringMaker.appendint(index).append(CommonSeps.getInstance().FORWARD_SLASH).appendshort(((int(angleFactory.getClosestDirection(index).getValue()) + 32768) % 65536 - 32768)).append(CommonSeps.getInstance().NEW_LINE)
        LogUtil.getInstance().putF(unicode(stringMaker), "main", "main")
# from jsinterop.annotations.JsType import JsType
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from jsinterop.annotations.JsMethod import JsMethod
# from jsinterop.annotations.JsConstructor import JsConstructor
# from jsinterop.annotations.JsProperty import JsProperty
from ab.org.allbinary.math.NamedAngle import NamedAngle
from ab.org.allbinary.math.FrameUtil import FrameUtil


def _AngleFactory_instance():
    return AngleFactory()

lazy_static(AngleFactory, "instance", _AngleFactory_instance)

