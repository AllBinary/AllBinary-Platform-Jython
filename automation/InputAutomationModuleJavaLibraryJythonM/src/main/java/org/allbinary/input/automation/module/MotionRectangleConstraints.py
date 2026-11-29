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
    

    def isTooSmall(self, rectangle):
        if rectangle.width < self.getMinDimension().width or rectangle.height < self.getMinDimension().height:
            return True
        else:
            return False
    

    def isAreaTooSmall(self, rectangle):
        if rectangle.width * rectangle.height < self.getMinArea():
            return True
        else:
            return False
    

    def isTooBig(self, rectangle):
        if rectangle.width > self.getMaxDimension().width or rectangle.height > self.getMaxDimension().height:
            return True
        else:
            return False
    

    # throws Exception
    def isValid(self, frame, bufferedImage, rectangle):
        raise RuntimeError()
    

    def setMinDimension(self, minDimension):
        self.minDimension = minDimension
    

    def setMaxDimension(self, maxDimension):
        self.maxDimension = maxDimension
    

    def getMaxMotionRectangles(self):
        return self.maxMotionRectangles
    

    def setMaxMotionRectangles(self, maxMotionRectangles):
        self.maxMotionRectangles = maxMotionRectangles
    

    def getMinArea(self):
        return self.minArea
    

    def setMinArea(self, minArea):
        self.minArea = minArea
# from java.awt.Dimension import Dimension
# from java.awt.Rectangle import Rectangle
# from java.awt.image.BufferedImage import BufferedImage


