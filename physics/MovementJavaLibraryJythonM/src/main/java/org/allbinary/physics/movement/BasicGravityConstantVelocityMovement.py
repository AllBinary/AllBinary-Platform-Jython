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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.physics.movement.BasicConstantVelocityMovement import BasicConstantVelocityMovement


@java_inherited_overloads
class BasicGravityConstantVelocityMovement(BasicConstantVelocityMovement):
    def _java_defaults(self):
        vars(self).setdefault("gravityUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.game.physics.acceleration.GravityUtil import GravityUtil
        self.gravityUtil = GravityUtil.getInstance()
    

    @java_hints(speedBasicDecimal="BasicDecimal")
    def __init__(self, speedBasicDecimal):
        BasicGravityConstantVelocityMovement._java_defaults(self)
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        super(BasicGravityConstantVelocityMovement, self).__init__(speedBasicDecimal, VelocityProperties(int(speedBasicDecimal.getUnscaled()), int(speedBasicDecimal.getUnscaled())))
        BasicGravityConstantVelocityMovement._init_fields(self)
    

    # throws Exception
    @java_hints(layer="AllBinaryGameLayer")
    def process(self, layer):
        from ab.org.allbinary.game.layer.AllBinaryGameLayer import AllBinaryGameLayer
        java_super_call(super(BasicGravityConstantVelocityMovement, self), "process", layer)
        self.gravityUtil.process(self.getVelocityProperties(), self.gravityUtil.GAME_GRAVITY_VELOCITY)
# from org.allbinary.game.layer.AllBinaryGameLayer import AllBinaryGameLayer
# from org.allbinary.game.physics.acceleration.GravityUtil import GravityUtil
# from org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal


