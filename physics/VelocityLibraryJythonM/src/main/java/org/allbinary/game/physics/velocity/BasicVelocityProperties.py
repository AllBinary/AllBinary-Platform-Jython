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

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.game.physics.velocity.BasicVelocityInterface import BasicVelocityInterface


class BasicVelocityProperties(BasicVelocityInterface):

    def _init_fields(self):
        from ab.org.allbinary.direction.DirectionUtil import DirectionUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.math.vector.AxisMathVectorUtil import AxisMathVectorUtil
        self.logUtil = LogUtil.getInstance()
        if "velocityXBasicDecimal" not in vars(self): self.velocityXBasicDecimal = None
        if "velocityYBasicDecimal" not in vars(self): self.velocityYBasicDecimal = None
        if "velocityZBasicDecimal" not in vars(self): self.velocityZBasicDecimal = None
        self.axisMathVectorUtil = AxisMathVectorUtil.getInstance()
        self.directionUtil = DirectionUtil.getInstance()
    

    def __init__(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        BasicVelocityProperties._init_fields(self)
        self.velocityXBasicDecimal = BasicDecimal(0)
        self.velocityYBasicDecimal = BasicDecimal(0)
        self.velocityZBasicDecimal = BasicDecimal(0)
    

    def zero(self):
        self.velocityXBasicDecimal.setint(0)
        self.velocityYBasicDecimal.setint(0)
        self.velocityZBasicDecimal.setint(0)
    

    def getVelocityXBasicDecimalP(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        return self.velocityXBasicDecimal
    

    def getVelocityYBasicDecimalP(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        return self.velocityYBasicDecimal
    

    def getVelocityZBasicDecimalP(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        return self.velocityZBasicDecimal
    

    @java_hints(magnitudeBasicDecimal="BasicDecimal", direction="Direction", otherDirection="Direction")
    def setVelocityWithBigDecimalAndDirection(self, magnitudeBasicDecimal, direction, otherDirection):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        from ab.org.allbinary.math.Angle import Angle
        angle = self.directionUtil.getAngle(direction)
        otherAngle = self.directionUtil.getAngle(otherDirection)
        self.setVelocityWithBigDecimal(magnitudeBasicDecimal, angle, otherAngle)
    

    @java_hints(magnitude="long", direction="Direction", otherDirection="Direction")
    def setVelocityWithDirection(self, magnitude, direction, otherDirection):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.math.Angle import Angle
        angle = self.directionUtil.getAngle(direction)
        otherAngle = self.directionUtil.getAngle(otherDirection)
        self.setVelocity(magnitude, angle, otherAngle)
    

    @java_hints(magnitudeBasicDecimal="BasicDecimal", direction="Direction", otherDirection="Direction")
    def addVelocityWithBigDecimalAndDirection(self, magnitudeBasicDecimal, direction, otherDirection):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        from ab.org.allbinary.math.Angle import Angle
        angle = self.directionUtil.getAngle(direction)
        otherAngle = self.directionUtil.getAngle(otherDirection)
        self.addVelocityWithBigDecimal(magnitudeBasicDecimal, angle, otherAngle)
    

    @java_hints(magnitude="long", direction="Direction", otherDirection="Direction")
    def addVelocityWithDirection(self, magnitude, direction, otherDirection):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.math.Angle import Angle
        angle = self.directionUtil.getAngle(direction)
        otherAngle = self.directionUtil.getAngle(otherDirection)
        self.addVelocity(magnitude, angle, otherAngle)
    

    @java_hints(magnitudeBasicDecimal="BasicDecimal", angle="Angle", otherAngle="Angle")
    def setVelocityWithBigDecimal(self, magnitudeBasicDecimal, angle, otherAngle):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        from ab.org.allbinary.math.Angle import Angle
        magnitude = magnitudeBasicDecimal.getUnscaled()
        self.setVelocity(magnitude, angle, otherAngle)
    

    @java_hints(magnitudeBasicDecimal="BasicDecimal", angle="Angle", otherAngle="Angle")
    def addVelocityWithBigDecimal(self, magnitudeBasicDecimal, angle, otherAngle):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        from ab.org.allbinary.math.Angle import Angle
        magnitude = magnitudeBasicDecimal.getUnscaled()
        self.addVelocity(magnitude, angle, otherAngle)
    

    @java_hints(magnitude="long", angle="Angle", otherAngle="Angle")
    def setVelocity(self, magnitude, angle, otherAngle):
        from ab.org.allbinary.math.Angle import Angle
        self.setVelocityi(magnitude, int(angle.getValue()), int(otherAngle.getValue()))
    

    @java_hints(magnitude="long", angle="Angle", otherAngle="Angle")
    def addVelocity(self, magnitude, angle, otherAngle):
        from ab.org.allbinary.math.Angle import Angle
        self.addVelocityi(magnitude, int(angle.getValue()), int(otherAngle.getValue()))
    

    @java_hints(magnitude="long", angle="int", otherAngle="int")
    def setVelocityi(self, magnitude, angle, otherAngle):
        xVector = (java_divide(self.axisMathVectorUtil.calculateX(magnitude, angle), self.velocityXBasicDecimal.getScaledFactorValue()))
        yVector = (java_divide(self.axisMathVectorUtil.calculateY(magnitude, angle), self.velocityYBasicDecimal.getScaledFactorValue()))
        zVector = (java_divide(self.axisMathVectorUtil.calculateZ(magnitude, otherAngle), self.velocityZBasicDecimal.getScaledFactorValue()))
        self.velocityXBasicDecimal.setlong(xVector)
        self.velocityYBasicDecimal.setlong(yVector)
        self.velocityZBasicDecimal.setlong(zVector)
    

    @java_hints(magnitude="long", angle="int", otherAngle="int")
    def addVelocityi(self, magnitude, angle, otherAngle):
        xVector = (java_divide(self.axisMathVectorUtil.calculateX(magnitude, angle), self.velocityXBasicDecimal.getScaledFactorValue()))
        yVector = (java_divide(self.axisMathVectorUtil.calculateY(magnitude, angle), self.velocityYBasicDecimal.getScaledFactorValue()))
        zVector = (java_divide(self.axisMathVectorUtil.calculateZ(magnitude, otherAngle), self.velocityZBasicDecimal.getScaledFactorValue()))
        self.velocityXBasicDecimal.addlong(xVector)
        self.velocityYBasicDecimal.addlong(yVector)
        self.velocityZBasicDecimal.addlong(zVector)
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.math.PositionStrings import PositionStrings
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        commonSeps = CommonSeps.getInstance()
        positionStrings = PositionStrings.getInstance()
        stringBuffer = StringMaker()
        stringUtil = StringUtil.getInstance()
        stringBuffer.append("Velocity ")
        stringBuffer.append(positionStrings.X_LABEL)
        stringBuffer.append(stringUtil.toString(self.velocityXBasicDecimal))
        stringBuffer.append(commonSeps.SPACE)
        stringBuffer.append(positionStrings.Y_LABEL)
        stringBuffer.append(stringUtil.toString(self.velocityYBasicDecimal))
        stringBuffer.append(commonSeps.SPACE)
        stringBuffer.append(positionStrings.Z_LABEL)
        stringBuffer.append(stringUtil.toString(self.velocityZBasicDecimal))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.direction.DirectionUtil import DirectionUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal
# from org.allbinary.logic.math.vector.AxisMathVectorUtil import AxisMathVectorUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.math.Angle import Angle
# from org.allbinary.math.PositionStrings import PositionStrings
# from org.allbinary.string.CommonSeps import CommonSeps


