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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
from ab.org.allbinary.game.physics.velocity.VelocityInterface import VelocityInterface


@java_inherited_overloads
class VelocityProperties(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicVelocityProperties, VelocityInterface))
    NULL_VELOCITY_PROPERTIES = None
    def _java_defaults(self):
        vars(self).setdefault("maxForwardVelocity", 0)
        vars(self).setdefault("maxReverseVelocity", 0)

    def _init_fields(self):
        if "maxForwardVelocity" not in vars(self): self.maxForwardVelocity = 0
        if "maxReverseVelocity" not in vars(self): self.maxReverseVelocity = 0
    

    @java_hints(maxForwardVelocity="int", maxReverseVelocity="int")
    def __init__(self, maxForwardVelocity, maxReverseVelocity):
        VelocityProperties._java_defaults(self)
        super(VelocityProperties, self).__init__()
        VelocityProperties._init_fields(self)
        self.setMaxForwardVelocity(maxForwardVelocity)
        self.setMaxReverseVelocity(maxReverseVelocity)
    

    def getMaxForwardVelocity(self):
        return self.maxForwardVelocity
    

    @java_hints(maxForwardVelocity="int")
    def setMaxForwardVelocity(self, maxForwardVelocity):
        self.maxForwardVelocity = maxForwardVelocity
    

    def getMaxReverseVelocity(self):
        return self.maxReverseVelocity
    

    @java_hints(maxReverseVelocity="int")
    def setMaxReverseVelocity(self, maxReverseVelocity):
        self.maxReverseVelocity = maxReverseVelocity
    

    def limitMaxXYForwardVelocity(self):
        self.limitMaxXYVelocity(self.getMaxForwardVelocity())
    

    def limitMaxXYReverseVelocity(self):
        self.limitMaxXYVelocity(self.getMaxReverseVelocity())
    

    def limitMaxYForwardVelocity(self):
        self.limitMaxYVelocity(self.getMaxForwardVelocity())
    

    def limitMaxYReverseVelocity(self):
        self.limitMaxYVelocity(self.getMaxReverseVelocity())
    

    def limitMaxXForwardVelocity(self):
        self.limitMaxXVelocity(self.getMaxForwardVelocity())
    

    def limitMaxXReverseVelocity(self):
        self.limitMaxXVelocity(self.getMaxReverseVelocity())
    

    def isOverXYMaxForwardVelocity(self):
        return self.isOverXYMaxVelocity(self.getMaxForwardVelocity())
    

    def isOverXYMaxReverseVelocity(self):
        return self.isOverXYMaxVelocity(self.getMaxReverseVelocity())
    

    def limitXYToForwardAndReverseMaxVelocity(self):
        self.limitMaxXYForwardVelocity()
        self.limitMaxXYReverseVelocity()
    

    @java_hints(maxVelocity="int")
    def limitMaxXYVelocity(self, maxVelocity):
        self.limitMaxXVelocity(maxVelocity)
        self.limitMaxYVelocity(maxVelocity)
    

    @java_hints(maxVelocity="int")
    def limitMaxPositiveYVelocity(self, maxVelocity):
        if self.velocityYBasicDecimal.getUnscaled() > maxVelocity:
            self.velocityYBasicDecimal.setint(maxVelocity)
    

    @java_hints(maxVelocity="int")
    def limitMaxNegativeYVelocity(self, maxVelocity):
        if self.velocityYBasicDecimal.getUnscaled() < (_jw if [_jw for _jw in (-maxVelocity,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            self.velocityYBasicDecimal.setint((_jw if [_jw for _jw in (-maxVelocity,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    @java_hints(maxVelocity="int")
    def limitMaxYVelocity(self, maxVelocity):
        self.limitMaxPositiveYVelocity(maxVelocity)
        self.limitMaxNegativeYVelocity(maxVelocity)
    

    @java_hints(maxVelocity="int")
    def limitMaxXVelocity(self, maxVelocity):
        if self.velocityXBasicDecimal.getUnscaled() > maxVelocity:
            self.velocityXBasicDecimal.setint(maxVelocity)
        if self.velocityXBasicDecimal.getUnscaled() < (_jw if [_jw for _jw in (-maxVelocity,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            self.velocityXBasicDecimal.setint((_jw if [_jw for _jw in (-maxVelocity,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    @java_hints(maxVelocity="int")
    def isOverXYMaxVelocity(self, maxVelocity):
        if self.velocityXBasicDecimal.getUnscaled() > maxVelocity:
            return True
        if self.velocityXBasicDecimal.getUnscaled() < (_jw if [_jw for _jw in (-maxVelocity,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            return True
        if self.velocityYBasicDecimal.getUnscaled() > maxVelocity:
            return True
        if self.velocityYBasicDecimal.getUnscaled() < (_jw if [_jw for _jw in (-maxVelocity,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            return True
        return False
    

    @java_hints(magnitude="long", angle="int", otherAngle="int")
    def setVelocityi(self, magnitude, angle, otherAngle):
        java_super_call(super(VelocityProperties, self), "setVelocityi", magnitude, angle, otherAngle)
        self.limitXYToForwardAndReverseMaxVelocity()
    

    @java_hints(magnitude="long", angle="int", otherAngle="int")
    def addVelocityi(self, magnitude, angle, otherAngle):
        java_super_call(super(VelocityProperties, self), "addVelocityi", magnitude, angle, otherAngle)
        self.limitXYToForwardAndReverseMaxVelocity()


def _VelocityProperties_NULL_VELOCITY_PROPERTIES():
    return VelocityProperties(0, 0)

lazy_static(VelocityProperties, "NULL_VELOCITY_PROPERTIES", _VelocityProperties_NULL_VELOCITY_PROPERTIES)

