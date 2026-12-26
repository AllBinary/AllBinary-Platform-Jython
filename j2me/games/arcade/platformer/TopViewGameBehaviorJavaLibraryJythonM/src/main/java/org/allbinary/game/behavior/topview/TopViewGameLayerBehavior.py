# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.game.behavior.topview

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.layer.behavior.GameLayerBehavior import GameLayerBehavior


@java_inherited_overloads
class TopViewGameLayerBehavior(GameLayerBehavior):
    def _java_defaults(self):
        vars(self).setdefault("maxGravityActionIndex", 0)
        vars(self).setdefault("isJumpAction", False)
        vars(self).setdefault("isJumpOver", False)
        vars(self).setdefault("isFallingWithoutJumpAttempt", False)
        vars(self).setdefault("gravityActionIndex", 0)

    def _init_fields(self):
        if "maxGravityActionIndex" not in vars(self): self.maxGravityActionIndex = 0
        self.isJumpAction = True
        self.isJumpOver = False
        self.isFallingWithoutJumpAttempt = False
        self.gravityActionIndex = 0
    

    @java_hints(maxGravityActionIndex="int")
    def __init__(self, maxGravityActionIndex):
        TopViewGameLayerBehavior._java_defaults(self)
        super(TopViewGameLayerBehavior, self).__init__()
        TopViewGameLayerBehavior._init_fields(self)
        self.maxGravityActionIndex = maxGravityActionIndex
    

    def gravity(self):
        if self.gravityActionIndex == 0:
            self.gravityActionIndex = self.gravityActionIndex + 1 if self.gravityActionIndex != 2147483647 else -2147483648
            self.isFallingWithoutJumpAttempt = True
    

    @java_hints(velocityProperties="VelocityProperties")
    def land(self, velocityProperties):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        velocityProperties.getVelocityYBasicDecimalP().setint(0)
        self.landReset()
    

    def landReset(self):
        self.gravityActionIndex = 0
        self.isFallingWithoutJumpAttempt = False
        self.isJumpAction = True
        self.isJumpOver = False
    

    @java_hints(velocityProperties="VelocityProperties", acceleration="BasicAccelerationProperties", jumpBehavior="InitialJumpBehavior", accelerationMultiplier="int")
    def up(self, velocityProperties, acceleration, jumpBehavior, accelerationMultiplier):
        from ab.org.allbinary.game.physics.acceleration.BasicAccelerationProperties import BasicAccelerationProperties
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        if not (self.isJumpOver):
            if self.gravityActionIndex < self.maxGravityActionIndex:
                acceleration2 = -acceleration.getForward() * accelerationMultiplier
                velocityProperties.getVelocityYBasicDecimalP().addint(acceleration2)
                velocityProperties.limitXYToForwardAndReverseMaxVelocity()
                self.gravityActionIndex = self.gravityActionIndex + 1 if self.gravityActionIndex != 2147483647 else -2147483648
            else:
                pass
        else:
            pass
        if self.isJumpAction:
            jumpBehavior.process()
            self.isJumpAction = False
    

    @java_hints(velocityProperties="VelocityProperties")
    def inputFrames(self, velocityProperties):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        if self.gravityActionIndex > 0 and velocityProperties.getVelocityYBasicDecimalP().getUnscaled() > 0:
            self.isJumpOver = True
# from org.allbinary.game.physics.acceleration.BasicAccelerationProperties import BasicAccelerationProperties
# from org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties


