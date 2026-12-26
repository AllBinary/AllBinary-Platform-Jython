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
# package org.allbinary.direction

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class DirectionUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.math.Angle import Angle
        self.directionArray = [None] * (10)
        self.directionArray2 = [None] * (10)
    

    @staticmethod
    def getInstance():
        return DirectionUtil.instance
    

    def __init__(self):
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        DirectionUtil._init_fields(self)
        angleFactory = AngleFactory.getInstance()
        directionFactory = DirectionFactory.getInstance()
        self.directionArray[directionFactory.LEFT.getValue()] = angleFactory.LEFT
        self.directionArray[directionFactory.RIGHT.getValue()] = angleFactory.RIGHT
        self.directionArray[directionFactory.UP.getValue()] = angleFactory.UP
        self.directionArray[directionFactory.DOWN.getValue()] = angleFactory.DOWN
        self.directionArray2[directionFactory.LEFT.getValue()] = angleFactory.LEFT
        self.directionArray2[directionFactory.RIGHT.getValue()] = angleFactory.RIGHT
        self.directionArray2[directionFactory.UP.getValue()] = angleFactory.UP
        self.directionArray2[directionFactory.DOWN.getValue()] = angleFactory.DOWN
    

    @java_hints(direction="Direction")
    def getAngle(self, direction):
        from ab.org.allbinary.math.Angle import Angle
        return self.directionArray2[direction.getValue()]
    

    @java_hints(direction="Direction")
    def getFrameAngle(self, direction):
        from ab.org.allbinary.math.Angle import Angle
        return self.directionArray[direction.getValue()]
# from org.allbinary.math.Angle import Angle
# from org.allbinary.math.AngleFactory import AngleFactory


def _DirectionUtil_instance():
    return DirectionUtil()

lazy_static(DirectionUtil, "instance", _DirectionUtil_instance)

