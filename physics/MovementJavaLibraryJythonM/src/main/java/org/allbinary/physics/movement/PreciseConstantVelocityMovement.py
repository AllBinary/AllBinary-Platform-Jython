# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.physics.movement

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.physics.movement.BasicConstantVelocityMovement import BasicConstantVelocityMovement


@java_inherited_overloads
class PreciseConstantVelocityMovement(BasicConstantVelocityMovement):
    def _java_defaults(self):
        vars(self).setdefault("accumulatedX", 0)
        vars(self).setdefault("accumulatedY", 0)
        vars(self).setdefault("accumulatedZ", 0)
        vars(self).setdefault("factorValue", 0)

    def _init_fields(self):
        from ab.org.allbinary.logic.math.ScaleFactorFactory import ScaleFactorFactory
        if "accumulatedX" not in vars(self): self.accumulatedX = 0
        if "accumulatedY" not in vars(self): self.accumulatedY = 0
        if "accumulatedZ" not in vars(self): self.accumulatedZ = 0
        self.factorValue = ScaleFactorFactory.getInstance().DEFAULT_SCALE_VALUE
    

    @java_hints(basicDecimal="BasicDecimal", velocityProperties="BasicVelocityProperties")
    def __init__(self, basicDecimal, velocityProperties):
        PreciseConstantVelocityMovement._java_defaults(self)
        from ab.org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        super(PreciseConstantVelocityMovement, self).__init__(basicDecimal, velocityProperties)
        PreciseConstantVelocityMovement._init_fields(self)
    

    @java_hints(speedBasicDecimal="BasicDecimal", angle="int", otherAngle="int")
    def init(self, speedBasicDecimal, angle, otherAngle):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        pass
    

    # throws Exception
    @java_hints(layer="AllBinaryGameLayer")
    def process(self, layer):
        from ab.org.allbinary.game.layer.AllBinaryGameLayer import AllBinaryGameLayer
        from ab.org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
        from ab.org.allbinary.logic.math.MathUtil import MathUtil
        mathUtil = MathUtil.getInstance()
        velocityProperties = self.getVelocityProperties()
        self.accumulatedX = int((self.accumulatedX + velocityProperties.getVelocityXBasicDecimalP().getUnscaled()))
        self.accumulatedY = int((self.accumulatedY + velocityProperties.getVelocityYBasicDecimalP().getUnscaled()))
        self.accumulatedZ = int((self.accumulatedZ + velocityProperties.getVelocityZBasicDecimalP().getUnscaled()))
        layer.moveDXYZ(java_idiv(self.accumulatedX, self.factorValue), java_idiv(self.accumulatedY, self.factorValue), java_idiv(self.accumulatedZ, self.factorValue))
        if mathUtil.abs(self.accumulatedX) > self.factorValue:
            self.accumulatedX = 0
        if mathUtil.abs(self.accumulatedY) > self.factorValue:
            self.accumulatedY = 0
        if mathUtil.abs(self.accumulatedZ) > self.factorValue:
            self.accumulatedZ = 0
# from org.allbinary.game.layer.AllBinaryGameLayer import AllBinaryGameLayer
# from org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal
# from org.allbinary.logic.math.MathUtil import MathUtil
# from org.allbinary.logic.math.ScaleFactorFactory import ScaleFactorFactory


