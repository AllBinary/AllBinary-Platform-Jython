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
# package org.allbinary.media.image.comparison.motion

from __future__ import absolute_import, division, print_function, unicode_literals



# Java interface
class MotionRectangleConstraintsInterface(object):
    

    def getMaxMotionRectangles(self):
        raise NotImplementedError()
    

    def getMinDimension(self):
        raise NotImplementedError()
    

    def getMinArea(self):
        raise NotImplementedError()
    

    def getMaxDimension(self):
        raise NotImplementedError()
    

    def isTooSmall(self, rectangle):
        raise NotImplementedError()
    

    def isAreaTooSmall(self, rectangle):
        raise NotImplementedError()
    

    def isTooBig(self, rectangle):
        raise NotImplementedError()
    

    # throws Exception
    def isValid(self, frame, bufferedImage, rectangle):
        raise NotImplementedError()
# from java.awt.Dimension import Dimension
# from java.awt.Rectangle import Rectangle
# from java.awt.image.BufferedImage import BufferedImage


