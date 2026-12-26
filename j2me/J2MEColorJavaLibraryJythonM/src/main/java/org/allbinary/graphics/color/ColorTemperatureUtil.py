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
# package org.allbinary.graphics.color

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ColorTemperatureUtil(object):
    instance = None

    def _init_fields(self):
        self.basicColorFactory = BasicColorFactory.getInstance()

    def __init__(self):
        ColorTemperatureUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ColorTemperatureUtil.instance
    

    @java_hints(thirdTemp="int")
    def getBasicColor(self, thirdTemp):
        basicColor = self.basicColorFactory.RED
        if thirdTemp > 3700:
            basicColor = self.basicColorFactory.PURPLE
        elif thirdTemp > 3200:
            basicColor = self.basicColorFactory.BLUE
        elif thirdTemp > 2700:
            basicColor = self.basicColorFactory.PUCE
        elif thirdTemp > 2200:
            basicColor = self.basicColorFactory.WHITE
        elif thirdTemp > 1700:
            basicColor = self.basicColorFactory.GREEN
        elif thirdTemp > 1200:
            basicColor = self.basicColorFactory.YELLOW
        elif thirdTemp > 700:
            basicColor = self.basicColorFactory.ORANGE
        return basicColor
from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory


def _ColorTemperatureUtil_instance():
    return ColorTemperatureUtil()

lazy_static(ColorTemperatureUtil, "instance", _ColorTemperatureUtil_instance)

