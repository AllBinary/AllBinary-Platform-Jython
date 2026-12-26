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
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.VectorBaseRotationAnimation import VectorBaseRotationAnimation


@java_inherited_overloads
class VectorRotationAnimation(VectorBaseRotationAnimation):
    

    @java_hints(currentPoints="list[list[list[int]]]", basicColor="BasicColor", animationBehavior="AnimationBehavior")
    def __init__(self, currentPoints, basicColor, animationBehavior):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        super(VectorRotationAnimation, self).__init__(AngleInfo.getInstance(((int((java_idiv(AngleFactory.getInstance().TOTAL_ANGLE, len(currentPoints)))) + 32768) % 65536 - 32768)), currentPoints, basicColor, animationBehavior)
        self.angleInfo.adjustAngle(self.getFrame())
    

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
    

    @java_hints(index="int")
    def setFrame(self, index):
        java_super_call(super(VectorRotationAnimation, self), "setFrame", index)
        self.angleInfo.adjustAngle(self.getFrame())
    

    @java_hints(newAngle="int")
    def adjustFrame(self, newAngle):
        self.setFrame(self.frameUtil.getFrameForAngle(newAngle, int(self.angleInfo.getAngleIncrementInfo().getAngleIncrement())))
    

    @java_hints(newAngle="Angle")
    def adjustFrameToAngle(self, newAngle):
        from ab.org.allbinary.math.Angle import Angle
        self.adjustFrame(newAngle.getValue())
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.math.Angle import Angle
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.math.AngleInfo import AngleInfo


