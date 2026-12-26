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
# package org.allbinary.game.physics.velocity

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class BasicVelocityInterface(object):
    

    def getVelocityXBasicDecimalP(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        raise NotImplementedError()
    

    def getVelocityYBasicDecimalP(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        raise NotImplementedError()
    

    def zero(self):
        raise NotImplementedError()
    

    @java_hints(magnitudeBasicDecimal="BasicDecimal", direction="Direction", otherDirection="Direction")
    def setVelocityWithBigDecimalAndDirection(self, magnitudeBasicDecimal, direction, otherDirection):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        raise NotImplementedError()
    

    @java_hints(magnitudeBasicDecimal="BasicDecimal", direction="Direction", otherDirection="Direction")
    def addVelocityWithBigDecimalAndDirection(self, magnitudeBasicDecimal, direction, otherDirection):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        raise NotImplementedError()
    

    @java_hints(magnitude="long", direction="Direction", otherDirection="Direction")
    def setVelocityWithDirection(self, magnitude, direction, otherDirection):
        from ab.org.allbinary.direction.Direction import Direction
        raise NotImplementedError()
    

    @java_hints(magnitude="long", direction="Direction", otherDirection="Direction")
    def addVelocityWithDirection(self, magnitude, direction, otherDirection):
        from ab.org.allbinary.direction.Direction import Direction
        raise NotImplementedError()
    

    @java_hints(magnitudeBasicDecimal="BasicDecimal", angle="Angle", otherAngle="Angle")
    def setVelocityWithBigDecimal(self, magnitudeBasicDecimal, angle, otherAngle):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        from ab.org.allbinary.math.Angle import Angle
        raise NotImplementedError()
    

    @java_hints(magnitudeBasicDecimal="BasicDecimal", angle="Angle", otherAngle="Angle")
    def addVelocityWithBigDecimal(self, magnitudeBasicDecimal, angle, otherAngle):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        from ab.org.allbinary.math.Angle import Angle
        raise NotImplementedError()
    

    @java_hints(magnitude="long", angle="Angle", otherAngle="Angle")
    def setVelocity(self, magnitude, angle, otherAngle):
        from ab.org.allbinary.math.Angle import Angle
        raise NotImplementedError()
    

    @java_hints(magnitude="long", angle="Angle", otherAngle="Angle")
    def addVelocity(self, magnitude, angle, otherAngle):
        from ab.org.allbinary.math.Angle import Angle
        raise NotImplementedError()
    

    @java_hints(magnitude="long", angle="int", otherAngle="int")
    def addVelocityi(self, magnitude, angle, otherAngle):
        raise NotImplementedError()
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal
# from org.allbinary.math.Angle import Angle


