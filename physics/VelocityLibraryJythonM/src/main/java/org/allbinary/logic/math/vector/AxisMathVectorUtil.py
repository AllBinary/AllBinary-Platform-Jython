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
# package org.allbinary.logic.math.vector

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AxisMathVectorUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.math.NoDecimalTrigTable import NoDecimalTrigTable
        self.noDecimalTrigTable = NoDecimalTrigTable.getInstance()

    def __init__(self):
        AxisMathVectorUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AxisMathVectorUtil.instance
    

    def calculateX(self, magnitude, angle):
        return java_divide(magnitude * self.noDecimalTrigTable.cos(angle), 10)
    

    def calculateY(self, magnitude, angle):
        return java_divide(magnitude * self.noDecimalTrigTable.sin(angle), 10)
    

    def calculateZ(self, magnitude, otherAngle):
        return java_divide(magnitude * self.noDecimalTrigTable.sin(otherAngle), 10)
# from org.allbinary.math.NoDecimalTrigTable import NoDecimalTrigTable


def _AxisMathVectorUtil_instance():
    return AxisMathVectorUtil()

lazy_static(AxisMathVectorUtil, "instance", _AxisMathVectorUtil_instance)

