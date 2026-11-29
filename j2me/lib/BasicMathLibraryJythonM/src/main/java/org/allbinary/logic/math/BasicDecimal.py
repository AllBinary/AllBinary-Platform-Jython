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
# package org.allbinary.logic.math

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicDecimal(object):
    ZERO_BIGDECIMAL = None

    def _init_fields(self):
        if "units" not in vars(self): self.units = 0
        if "scaled" not in vars(self): self.scaled = 0
        self.factor = ScaleFactorFactory.getInstance().DEFAULT_SCALE_FACTOR
        self.factorValue = ScaleFactorFactory.getInstance().DEFAULT_SCALE_VALUE
    

    @staticmethod
    def createBigDecimal(bigDecimal):
        return BasicDecimal(bigDecimal.getUnscaled())
    

    def __init__(self, units):
        BasicDecimal._init_fields(self)
        self.units = units
        self.updateScaled()
    

    def setint(self, value):
        self.units = value
        self.updateScaled()
    

    def setlong(self, value):
        self.units = value
        self.updateScaled()
    

    def set(self, bigDecimal):
        self.units = bigDecimal.getUnscaled()
        self.updateScaled()
    

    def addint(self, value):
        self.units = self.units + value
        self.updateScaled()
    

    def addlong(self, value):
        self.units = self.units + value
        self.updateScaled()
    

    def add(self, bigDecimal):
        self.units = self.units + bigDecimal.getUnscaled()
        self.updateScaled()
    

    def subtractint(self, value):
        self.units = self.units - value
        self.updateScaled()
    

    def subtractlong(self, value):
        self.units = self.units - value
        self.updateScaled()
    

    def subtract(self, bigDecimal):
        self.units = self.units - bigDecimal.getUnscaled()
        self.updateScaled()
    

    def multiplyint(self, value):
        self.units = self.units * value
        self.updateScaled()
    

    def multiplylong(self, value):
        self.units = self.units * value
        self.updateScaled()
    

    def multiply(self, bigDecimal):
        self.units = self.units * bigDecimal.getUnscaled()
        self.updateScaled()
    

    def divideint(self, value):
        self.units = int(self.units / value)
        self.updateScaled()
    

    def dividelong(self, value):
        self.units = int(self.units / value)
        self.updateScaled()
    

    def divide(self, bigDecimal):
        self.units = java_divide(self.units, bigDecimal.getUnscaled())
        self.updateScaled()
    

    def getUnscaled(self):
        return self.units
    

    def updateScaled(self):
        self.scaled = (int(self.units / self.factorValue))
    

    def getScaled(self):
        return self.scaled
    

    def toString(self):
        return unicode(self.units)

    def __str__(self):
        return self.toString()
    

    def getScaledFactor(self):
        return self.factor
    

    def getScaledFactorValue(self):
        return self.factorValue
from ab.org.allbinary.logic.math.ScaleFactorFactory import ScaleFactorFactory


def _BasicDecimal_ZERO_BIGDECIMAL():
    return BasicDecimal(0)

lazy_static(BasicDecimal, "ZERO_BIGDECIMAL", _BasicDecimal_ZERO_BIGDECIMAL)

