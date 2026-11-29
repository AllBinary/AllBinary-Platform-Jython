# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game.input.analog

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AnalogLocationInput(object):
    NULL_ANALOG_LOCATION_INPUT = None

    def _init_fields(self):
        if "playerId" not in vars(self): self.playerId = 0
        if "customGPoint" not in vars(self): self.customGPoint = None
        if "rz" not in vars(self): self.rz = 0
        if "rightTrigger" not in vars(self): self.rightTrigger = 0
        if "leftTrigger" not in vars(self): self.leftTrigger = 0
    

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
    

    def setRz(self, rz):
        self.rz = rz
    

    def getRightTrigger(self):
        return self.rightTrigger
    

    def setRightTrigger(self, rightTrigger):
        self.rightTrigger = rightTrigger
    

    def getLeftTrigger(self):
        return self.leftTrigger
    

    def setLeftTrigger(self, leftTrigger):
        self.leftTrigger = leftTrigger
# from org.allbinary.graphics.CustomGPoint import CustomGPoint


def _AnalogLocationInput_NULL_ANALOG_LOCATION_INPUT():
    return AnalogLocationInput(-1)

lazy_static(AnalogLocationInput, "NULL_ANALOG_LOCATION_INPUT", _AnalogLocationInput_NULL_ANALOG_LOCATION_INPUT)

