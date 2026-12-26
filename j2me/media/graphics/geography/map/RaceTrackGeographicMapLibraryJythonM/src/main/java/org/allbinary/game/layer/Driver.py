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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class Driver(object):
    NULL_DRIVER = None

    def _init_fields(self):
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        self.turnSpeed = SmallIntegerSingletonFactory.getInstance().getAt(0)
        self.trackPathSelectionSkill = SmallIntegerSingletonFactory.getInstance().getAt(0)
        if "aggression" not in vars(self): self.aggression = None
    

    @java_hints(turnSpeed="int", trackPathSelectionSkill="int", aggression="Aggression")
    def __init__(self, turnSpeed, trackPathSelectionSkill, aggression):
        Driver._init_fields(self)
        self.setTurnSpeed(turnSpeed)
        self.setTrackPathSelectionSkill(trackPathSelectionSkill)
        self.aggression = aggression
    

    def getTurnSpeed(self):
        return self.turnSpeed
    

    @java_hints(turnSpeed="int")
    def setTurnSpeed(self, turnSpeed):
        self.turnSpeed = turnSpeed
    

    def getTrackPathSelectionSkill(self):
        return self.trackPathSelectionSkill
    

    @java_hints(trackPathSelectionSkill="int")
    def setTrackPathSelectionSkill(self, trackPathSelectionSkill):
        self.trackPathSelectionSkill = trackPathSelectionSkill
    

    def getAggression(self):
        return self.aggression
    

    @java_hints(aggression="Aggression")
    def setAggression(self, aggression):
        self.aggression = aggression
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory


def _Driver_NULL_DRIVER():
    from ab.org.allbinary.game.layer.Aggression import Aggression
    from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
    return Driver(SmallIntegerSingletonFactory.getInstance().getAt(0), SmallIntegerSingletonFactory.getInstance().getAt(0), Aggression(SmallIntegerSingletonFactory.getInstance().getAt(0), SmallIntegerSingletonFactory.getInstance().getAt(0), SmallIntegerSingletonFactory.getInstance().getAt(0)))

lazy_static(Driver, "NULL_DRIVER", _Driver_NULL_DRIVER)

