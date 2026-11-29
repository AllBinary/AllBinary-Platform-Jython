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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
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
    

    def __init__(self, maxGravityActionIndex):
        TopViewGameLayerBehavior._java_defaults(self)
        super(TopViewGameLayerBehavior, self).__init__()
        TopViewGameLayerBehavior._init_fields(self)
        self.maxGravityActionIndex = maxGravityActionIndex
    

    def gravity(self):
        if self.gravityActionIndex == 0:
            self.gravityActionIndex += 1
            self.isFallingWithoutJumpAttempt = True
    

    def land(self, velocityProperties):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        velocityProperties.getVelocityYBasicDecimalP().setint(0)
        self.landReset()
    

    def landReset(self):
        self.gravityActionIndex = 0
        self.isFallingWithoutJumpAttempt = False
        self.isJumpAction = True
        self.isJumpOver = False
    

    def up(self, velocityProperties, acceleration, jumpBehavior, accelerationMultiplier):
        from ab.org.allbinary.game.physics.acceleration.BasicAccelerationProperties import BasicAccelerationProperties
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        if not (self.isJumpOver):
            if self.gravityActionIndex < self.maxGravityActionIndex:
                acceleration2 = -acceleration.getForward() * accelerationMultiplier
                velocityProperties.getVelocityYBasicDecimalP().addint(acceleration2)
                velocityProperties.limitXYToForwardAndReverseMaxVelocity()
                self.gravityActionIndex += 1
            else:
                pass
        else:
            pass
        if self.isJumpAction:
            jumpBehavior.process()
            self.isJumpAction = False
    

    def inputFrames(self, velocityProperties):
        from ab.org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties
        if self.gravityActionIndex > 0 and velocityProperties.getVelocityYBasicDecimalP().getUnscaled() > 0:
            self.isJumpOver = True
# from org.allbinary.game.physics.acceleration.BasicAccelerationProperties import BasicAccelerationProperties
# from org.allbinary.game.physics.velocity.VelocityProperties import VelocityProperties


