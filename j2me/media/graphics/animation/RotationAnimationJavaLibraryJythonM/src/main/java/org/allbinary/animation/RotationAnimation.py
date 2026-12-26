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
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
from ab.org.allbinary.animation.RotationAnimationInterface import RotationAnimationInterface


@java_inherited_overloads
class RotationAnimation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(IndexedAnimation, RotationAnimationInterface))
    def _java_defaults(self):
        vars(self).setdefault("frameUtil", None)
        vars(self).setdefault("directionUtil", None)
        vars(self).setdefault("angleInfo", None)
        vars(self).setdefault("circularIndexUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.direction.DirectionUtil import DirectionUtil
        from ab.org.allbinary.math.FrameUtil import FrameUtil
        self.frameUtil = FrameUtil.getInstance()
        self.directionUtil = DirectionUtil.getInstance()
        if "angleInfo" not in vars(self): self.angleInfo = None
        if "circularIndexUtil" not in vars(self): self.circularIndexUtil = None
    

    @java_hints(angleInfo="AngleInfo", circularIndexUtil="CircularIndexUtil", animationBehavior="AnimationBehavior")
    def __init__(self, angleInfo, circularIndexUtil, animationBehavior):
        RotationAnimation._java_defaults(self)
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        super(RotationAnimation, self).__init__(animationBehavior)
        RotationAnimation._init_fields(self)
        self.angleInfo = angleInfo
        self.circularIndexUtil = circularIndexUtil
    

    def nextRotationX(self):
        pass
    

    def previousRotationX(self):
        pass
    

    def nextRotation(self):
        self.angleInfo.adjustAngle(self.circularIndexUtil.next())
    

    def previousRotation(self):
        self.angleInfo.adjustAngle(self.circularIndexUtil.previous())
    

    def nextRotationZ(self):
        pass
    

    def previousRotationZ(self):
        pass
    

    @java_hints(index="int")
    def setFrame(self, index):
        self.circularIndexUtil.setIndex(index)
        newFrame = self.circularIndexUtil.getIndex()
        self.angleInfo.adjustAngle(newFrame)
    

    @java_hints(direction="Direction")
    def setFrameByDirection(self, direction):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.math.Angle import Angle
        angle = self.directionUtil.getFrameAngle(direction)
        self.adjustFrameToAngle(angle)
    

    @java_hints(angle="Angle")
    def setFrameToAngle(self, angle):
        from ab.org.allbinary.math.Angle import Angle
        self.adjustFrameToAngle(angle)
    

    @java_hints(angle="Angle")
    def adjustFrameToAngle(self, angle):
        from ab.org.allbinary.math.Angle import Angle
        self.adjustFrame(angle.getValue())
    

    @java_hints(angle="int")
    def adjustFrame(self, angle):
        self.setFrame(self.frameUtil.getFrameForAngle(angle, int(self.angleInfo.getAngleIncrementInfo().getAngleIncrement())))
    

    def getFrame(self):
        return self.circularIndexUtil.getIndex()
    

    def getSize(self):
        return self.circularIndexUtil.getSize()
    

    def getAngleInfoP(self):
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        return self.angleInfo
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        return unicode(StringMaker().append(java_super_call(super(RotationAnimation, self), "toString")).append("circularIndexUtil: ").append(unicode(self.circularIndexUtil)).append("angleInfo: ").append(unicode(self.angleInfo)))

    def __str__(self):
        return self.toString()
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.direction.DirectionUtil import DirectionUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.math.Angle import Angle
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.math.FrameUtil import FrameUtil
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil


