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
from ab.org.allbinary.media.image.comparison.ImageComparatorConstraintsInterface import ImageComparatorConstraintsInterface


class ImageComparatorConstraints(ImageComparatorConstraintsInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "avoidVector" not in vars(self): self.avoidVector = None
        if "maxNonMatchingPixelDeltas" not in vars(self): self.maxNonMatchingPixelDeltas = 0
        if "doImageComparisonEveryNthFrame" not in vars(self): self.doImageComparisonEveryNthFrame = 0
    

    @java_hints(doImageComparisonEveryNthFrame="int")
    def __init__(self, doImageComparisonEveryNthFrame):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        ImageComparatorConstraints._init_fields(self)
        self.doImageComparisonEveryNthFrame = doImageComparisonEveryNthFrame
        self.setAvoidVector(BasicArrayListD())
    

    def getAvoidVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.avoidVector
    

    @java_hints(frame="int", point="GPoint", color="Color")
    def isColorAllowed(self, frame, point, color):
        from ab.org.allbinary.graphics.GPoint import GPoint
        raise RuntimeError()
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(rectangle="Rectangle")
    def isCollisionWithAvoidRectangles_j1_1(self, rectangle):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.collision.RectangleCollisionUtil import RectangleCollisionUtil
        isCollsionWithAvoidRectangles = False
        avoidVector = self.getAvoidVector()
        size = avoidVector.size()
        for index in range(0, size):
            avoidRectangle = avoidVector.get(index)
            if getattr(RectangleCollisionUtil, "isCollision_j2_2", RectangleCollisionUtil.isCollision)(avoidRectangle, rectangle):
                isCollsionWithAvoidRectangles = True
        return isCollsionWithAvoidRectangles
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(point="GPoint")
    def isCollisionWithAvoidRectangles_j1_2(self, point):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.collision.RectangleCollisionUtil import RectangleCollisionUtil
        from ab.org.allbinary.graphics.GPoint import GPoint
        isCollsionWithAvoidRectangles = False
        avoidVector = self.getAvoidVector()
        size = avoidVector.size()
        for index in range(0, size):
            avoidRectangle = avoidVector.get(index)
            if getattr(RectangleCollisionUtil, "isCollision_j2_1", RectangleCollisionUtil.isCollision)(avoidRectangle, point):
                isCollsionWithAvoidRectangles = True
                break
        return isCollsionWithAvoidRectangles

    def isCollisionWithAvoidRectangles(self, *args):
        if len(args) == 1 and True and (args[0] is None or any(base.__name__ == "Rectangle" for base in type(args[0]).__mro__)):
            return ImageComparatorConstraints.__dict__["isCollisionWithAvoidRectangles_j1_1"].__get__(self, ImageComparatorConstraints)(*args)
        if len(args) == 1:
            return ImageComparatorConstraints.__dict__["isCollisionWithAvoidRectangles_j1_2"].__get__(self, ImageComparatorConstraints)(*args)
        implementation = ImageComparatorConstraints.__dict__.get("isCollisionWithAvoidRectangles_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ImageComparatorConstraints)(*args)
        return super(ImageComparatorConstraints, self).isCollisionWithAvoidRectangles(*args)
    

    @java_hints(avoidVector="BasicArrayList")
    def setAvoidVector(self, avoidVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.avoidVector = avoidVector
    

    def getMaxNonMatchingPixelDeltas(self):
        return self.maxNonMatchingPixelDeltas
    

    @java_hints(maxNonMatchingPixelDeltas="int")
    def setMaxNonMatchingPixelDeltas(self, maxNonMatchingPixelDeltas):
        self.maxNonMatchingPixelDeltas = maxNonMatchingPixelDeltas
    

    @java_hints(frame="int")
    def isFrameAllowed(self, frame):
        remainder = (java_irem(((_jw if [_jw for _jw in (frame + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)), self.doImageComparisonEveryNthFrame))
        self.logUtil.putF(" Frame: " + unicode(frame) + " remainder: " + unicode(remainder) + " this.doImageComparisonEveryNthFrame: " + unicode(self.doImageComparisonEveryNthFrame), self, "isCollisionWithAvoidRectangles")
        if remainder == 0:
            return True
        else:
            return False
    

    # throws Exception
    @java_hints(bufferedImage="BufferedImage")
    def isImageValid(self, bufferedImage):
        raise RuntimeError()
    

    def log(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        avoidVector = self.getAvoidVector()
        size = avoidVector.size()
        for index in range(0, size):
            avoidRectangle = avoidVector.get(index)
            self.logUtil.putF("Avoid Rectangle: " + java_str(avoidRectangle), self, "log")
# from java.awt.Color import Color
# from java.awt.Rectangle import Rectangle
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.collision.RectangleCollisionUtil import RectangleCollisionUtil
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


