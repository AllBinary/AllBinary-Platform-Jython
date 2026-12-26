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
# package org.allbinary.media.image.analysis

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class ColorRangeInterface(object):
    

    def getMinRed(self):
        raise NotImplementedError()
    

    @java_hints(minRed="int")
    def setMinRed(self, minRed):
        raise NotImplementedError()
    

    def getMaxRed(self):
        raise NotImplementedError()
    

    @java_hints(maxRed="int")
    def setMaxRed(self, maxRed):
        raise NotImplementedError()
    

    def getMinGreen(self):
        raise NotImplementedError()
    

    @java_hints(minGreen="int")
    def setMinGreen(self, minGreen):
        raise NotImplementedError()
    

    def getMaxGreen(self):
        raise NotImplementedError()
    

    @java_hints(maxGreen="int")
    def setMaxGreen(self, maxGreen):
        raise NotImplementedError()
    

    def getMinBlue(self):
        raise NotImplementedError()
    

    @java_hints(minBlue="int")
    def setMinBlue(self, minBlue):
        raise NotImplementedError()
    

    def getMaxBlue(self):
        raise NotImplementedError()
    

    @java_hints(maxBlue="int")
    def setMaxBlue(self, maxBlue):
        raise NotImplementedError()
    

    @java_hints(color="Color")
    def isInRange(self, color):
        raise NotImplementedError()
# from java.awt.Color import Color


