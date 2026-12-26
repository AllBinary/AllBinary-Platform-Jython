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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.physics.movement.Movement import Movement


@java_inherited_overloads
class ConstantVelocityNotifyViewChangeMovement(Movement):
    def _java_defaults(self):
        vars(self).setdefault("basicVelocityProperties", None)
        vars(self).setdefault("speedBasicDecimal", None)
        vars(self).setdefault("axisMathVectorUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.math.vector.AxisMathVectorUtil import AxisMathVectorUtil
        if "basicVelocityProperties" not in vars(self): self.basicVelocityProperties = None
        if "speedBasicDecimal" not in vars(self): self.speedBasicDecimal = None
        self.axisMathVectorUtil = AxisMathVectorUtil.getInstance()
    

    def __init__(self):
        ConstantVelocityNotifyViewChangeMovement._java_defaults(self)
        from ab.org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        super(ConstantVelocityNotifyViewChangeMovement, self).__init__()
        ConstantVelocityNotifyViewChangeMovement._init_fields(self)
        self.speedBasicDecimal = BasicDecimal.ZERO_BIGDECIMAL
        self.basicVelocityProperties = BasicVelocityProperties()
    

    @java_hints(speedBasicDecimal="BasicDecimal", angle="int", otherAngle="int")
    def init(self, speedBasicDecimal, angle, otherAngle):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        self.speedBasicDecimal = speedBasicDecimal
        angleFactory = AngleFactory.getInstance()
        self.basicVelocityProperties.setVelocityWithBigDecimal(speedBasicDecimal, angleFactory.getAt(angle), angleFactory.getAt(otherAngle))
    

    @java_hints(layer="AllBinaryLayer", radius="long", angle="int", otherAngle="int")
    def moveOutsideRadius(self, layer, radius, angle, otherAngle):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        scaleFactorValue = self.speedBasicDecimal.getScaledFactorValue()
        xVector = int((java_divide(self.axisMathVectorUtil.calculateX(radius, angle), scaleFactorValue)))
        yVector = int((java_divide(self.axisMathVectorUtil.calculateY(radius, angle), scaleFactorValue)))
        zVector = int((java_divide(self.axisMathVectorUtil.calculateZ(radius, otherAngle), scaleFactorValue)))
        layer.moveDXYZ(xVector, yVector, zVector)
    

    # throws Exception
    @java_hints(layer="AllBinaryGameLayer")
    def process(self, layer):
        from ab.org.allbinary.game.layer.AllBinaryGameLayer import AllBinaryGameLayer
        x = self.basicVelocityProperties.getVelocityXBasicDecimalP().getScaled()
        y = self.basicVelocityProperties.getVelocityYBasicDecimalP().getScaled()
        z = self.basicVelocityProperties.getVelocityZBasicDecimalP().getScaled()
        layer.moveDXYZ(x, y, z)
        if x != 0 or y != 0 or z != 0:
            layer.onViewPositionChangeEvent()
    

    def stop(self):
        self.basicVelocityProperties.zero()
# from org.allbinary.game.layer.AllBinaryGameLayer import AllBinaryGameLayer
# from org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal
# from org.allbinary.logic.math.vector.AxisMathVectorUtil import AxisMathVectorUtil
# from org.allbinary.math.AngleFactory import AngleFactory


