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
# package org.allbinary.input.automation.module

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.media.image.comparison.motion.MotionRectangleConstraintsInterface import MotionRectangleConstraintsInterface


class MotionRectangleConstraints(MotionRectangleConstraintsInterface):

    def _init_fields(self):
        if "minDimension" not in vars(self): self.minDimension = None
        if "maxDimension" not in vars(self): self.maxDimension = None
        if "maxMotionRectangles" not in vars(self): self.maxMotionRectangles = 0
        if "minArea" not in vars(self): self.minArea = 0
    

    def __init__(self):
        MotionRectangleConstraints._init_fields(self)
    

    def getMinDimension(self):
        return self.minDimension
    

    def getMaxDimension(self):
        return self.maxDimension
    

    @java_hints(rectangle="Rectangle")
    def isTooSmall(self, rectangle):
        if rectangle.width < self.getMinDimension().width or rectangle.height < self.getMinDimension().height:
            return True
        else:
            return False
    

    @java_hints(rectangle="Rectangle")
    def isAreaTooSmall(self, rectangle):
        if rectangle.width * rectangle.height < self.getMinArea():
            return True
        else:
            return False
    

    @java_hints(rectangle="Rectangle")
    def isTooBig(self, rectangle):
        if rectangle.width > self.getMaxDimension().width or rectangle.height > self.getMaxDimension().height:
            return True
        else:
            return False
    

    # throws Exception
    @java_hints(frame="int", bufferedImage="BufferedImage", rectangle="Rectangle")
    def isValid(self, frame, bufferedImage, rectangle):
        raise RuntimeError()
    

    @java_hints(minDimension="Dimension")
    def setMinDimension(self, minDimension):
        self.minDimension = minDimension
    

    @java_hints(maxDimension="Dimension")
    def setMaxDimension(self, maxDimension):
        self.maxDimension = maxDimension
    

    def getMaxMotionRectangles(self):
        return self.maxMotionRectangles
    

    @java_hints(maxMotionRectangles="int")
    def setMaxMotionRectangles(self, maxMotionRectangles):
        self.maxMotionRectangles = maxMotionRectangles
    

    def getMinArea(self):
        return self.minArea
    

    @java_hints(minArea="int")
    def setMinArea(self, minArea):
        self.minArea = minArea
# from java.awt.Dimension import Dimension
# from java.awt.Rectangle import Rectangle
# from java.awt.image.BufferedImage import BufferedImage


