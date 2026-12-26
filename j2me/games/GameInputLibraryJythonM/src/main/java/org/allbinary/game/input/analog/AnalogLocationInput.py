# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game.input.analog

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AnalogLocationInput(object):
    NULL_ANALOG_LOCATION_INPUT = None

    def _init_fields(self):
        if "playerId" not in vars(self): self.playerId = 0
        if "customGPoint" not in vars(self): self.customGPoint = None
        if "rz" not in vars(self): self.rz = 0
        if "rightTrigger" not in vars(self): self.rightTrigger = 0
        if "leftTrigger" not in vars(self): self.leftTrigger = 0
    

    @java_hints(playerId="int")
    def __init__(self, playerId):
        from ab.org.allbinary.graphics.CustomGPoint import CustomGPoint
        AnalogLocationInput._init_fields(self)
        self.playerId = playerId
        self.customGPoint = CustomGPoint(0, 0, 0)
    

    def getPlayerId(self):
        return self.playerId
    

    def getCustomGPoint(self):
        from ab.org.allbinary.graphics.CustomGPoint import CustomGPoint
        return self.customGPoint
    

    def getRz(self):
        return self.rz
    

    @java_hints(rz="int")
    def setRz(self, rz):
        self.rz = rz
    

    def getRightTrigger(self):
        return self.rightTrigger
    

    @java_hints(rightTrigger="int")
    def setRightTrigger(self, rightTrigger):
        self.rightTrigger = rightTrigger
    

    def getLeftTrigger(self):
        return self.leftTrigger
    

    @java_hints(leftTrigger="int")
    def setLeftTrigger(self, leftTrigger):
        self.leftTrigger = leftTrigger
# from org.allbinary.graphics.CustomGPoint import CustomGPoint


def _AnalogLocationInput_NULL_ANALOG_LOCATION_INPUT():
    return AnalogLocationInput(-1)

lazy_static(AnalogLocationInput, "NULL_ANALOG_LOCATION_INPUT", _AnalogLocationInput_NULL_ANALOG_LOCATION_INPUT)

