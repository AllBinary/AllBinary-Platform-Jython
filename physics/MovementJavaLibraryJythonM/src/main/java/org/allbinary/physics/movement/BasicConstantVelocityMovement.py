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
# package org.allbinary.physics.movement

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.physics.velocity.VelocityInterfaceCompositeInterface import VelocityInterfaceCompositeInterface
from ab.org.allbinary.physics.movement.Movement import Movement


@java_inherited_overloads
class BasicConstantVelocityMovement(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Movement, VelocityInterfaceCompositeInterface))
    def _java_defaults(self):
        vars(self).setdefault("velocityProperties", None)
        vars(self).setdefault("speedBasicDecimal", None)
        vars(self).setdefault("axisMathVectorUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        from ab.org.allbinary.logic.math.vector.AxisMathVectorUtil import AxisMathVectorUtil
        if "velocityProperties" not in vars(self): self.velocityProperties = None
        self.speedBasicDecimal = BasicDecimal.ZERO_BIGDECIMAL
        self.axisMathVectorUtil = AxisMathVectorUtil.getInstance()
    

    def __init__(self, basicDecimal, velocityProperties):
        BasicConstantVelocityMovement._java_defaults(self)
        from ab.org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        super(BasicConstantVelocityMovement, self).__init__()
        BasicConstantVelocityMovement._init_fields(self)
        self.setSpeedBasicDecimal(basicDecimal)
        self.velocityProperties = velocityProperties
    

    def init(self, speedBasicDecimal, angle, otherAngle):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        self.speedBasicDecimal = speedBasicDecimal
        angleFactory = AngleFactory.getInstance()
        self.velocityProperties.setVelocityWithBigDecimal(speedBasicDecimal, angleFactory.getAt(angle), angleFactory.getAt(otherAngle))
    

    def moveOutsideRadius(self, layer, radius, angle, otherAngle):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        scaleFactorValue = self.speedBasicDecimal.getScaledFactorValue()
        xVector = int((java_divide(self.axisMathVectorUtil.calculateX(radius, angle), scaleFactorValue)))
        yVector = int((java_divide(self.axisMathVectorUtil.calculateY(radius, angle), scaleFactorValue)))
        zVector = int((java_divide(self.axisMathVectorUtil.calculateZ(radius, otherAngle), scaleFactorValue)))
        layer.moveDXYZ(xVector, yVector, zVector)
    

    # throws Exception
    def process(self, layer):
        from ab.org.allbinary.game.layer.AllBinaryGameLayer import AllBinaryGameLayer
        layer.moveDXYZ(self.velocityProperties.getVelocityXBasicDecimalP().getScaled(), self.velocityProperties.getVelocityYBasicDecimalP().getScaled(), self.velocityProperties.getVelocityZBasicDecimalP().getScaled())
    

    def toString(self):
        return unicode(self.velocityProperties)

    def __str__(self):
        return self.toString()
    

    def stop(self):
        self.velocityProperties.zero()
    

    def getVelocityProperties(self):
        from ab.org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
        return self.velocityProperties
    

    def setVelocityProperties(self, velocityProperties):
        from ab.org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
        self.velocityProperties = velocityProperties
    

    def setSpeedBasicDecimal(self, speedBasicDecimal):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        self.speedBasicDecimal = speedBasicDecimal
    

    def getSpeedBasicDecimal(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        return self.speedBasicDecimal
# from org.allbinary.game.layer.AllBinaryGameLayer import AllBinaryGameLayer
# from org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal
# from org.allbinary.logic.math.vector.AxisMathVectorUtil import AxisMathVectorUtil
# from org.allbinary.math.AngleFactory import AngleFactory


