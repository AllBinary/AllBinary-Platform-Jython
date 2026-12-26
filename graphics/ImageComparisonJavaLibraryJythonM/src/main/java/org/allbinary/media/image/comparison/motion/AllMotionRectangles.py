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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.media.image.comparison.motion.MotionRectangles import MotionRectangles


@java_inherited_overloads
class AllMotionRectangles(MotionRectangles):
    NAME = "allMotionRectangles_"
    

    @java_hints(imageComparisonResult="ImageComparisonResult")
    def __init__(self, imageComparisonResult):
        from ab.org.allbinary.media.image.comparison.ImageComparisonResult import ImageComparisonResult
        super(AllMotionRectangles, self).__init__(AllMotionRectangles.NAME, imageComparisonResult)
        self.createMotionRectangles(imageComparisonResult)
    

    # throws Exception
    @java_hints(imageComparisonInfo="ImageComparisonResult")
    def createMotionRectangles(self, imageComparisonInfo):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.media.image.comparison.ImageComparisonResult import ImageComparisonResult
        from ab.org.allbinary.media.image.comparison.pixel.PixelDelta import PixelDelta
        vector = imageComparisonInfo.getNonMatchingPixelVector()
        size = vector.size()
        for index in range(0, size):
            pixelDelta = vector.get(index)
            self.addPixelDeltaToAMotionRectangle(pixelDelta)
    

    # throws Exception
    @java_hints(pixelDelta="PixelDelta")
    def addPixelDeltaToExistingMotionRectangle(self, pixelDelta):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.media.image.comparison.pixel.PixelDelta import PixelDelta
        vector = self.getVector()
        size = vector.size()
        for index in range(0, size):
            motionRectangle = vector.get(index)
            if self.shouldPixelDeltaPartOfMotionRectangle(motionRectangle, pixelDelta):
                newWidth = pixelDelta.getPoint().getX() - motionRectangle.getRectangle().x
                newHeight = pixelDelta.getPoint().getY() - motionRectangle.getRectangle().y
                if newWidth < motionRectangle.getRectangle().width:
                    newWidth = motionRectangle.getRectangle().width
                if newHeight < motionRectangle.getRectangle().height:
                    newHeight = motionRectangle.getRectangle().height
                motionRectangle.getRectangle().setSize(newWidth, newHeight)
                return True
        return False
    

    # throws Exception
    @java_hints(pixelDelta="PixelDelta")
    def addPixelDeltaToAMotionRectangle(self, pixelDelta):
        from ab.org.allbinary.media.image.comparison.motion.MotionRectangle import MotionRectangle
        from ab.org.allbinary.media.image.comparison.pixel.PixelDelta import PixelDelta
        if not (self.addPixelDeltaToExistingMotionRectangle(pixelDelta)):
            newRectangle = Rectangle(pixelDelta.getPoint().getX(), pixelDelta.getPoint().getY(), 1, 1)
            motionRectangle = MotionRectangle(newRectangle)
            motionRectangle.getPixelDeltaVector().add(pixelDelta)
            self.getVector().add(motionRectangle)
    

    # throws Exception
    @java_hints(motionRectangle="MotionRectangle", pixelDelta="PixelDelta")
    def shouldPixelDeltaPartOfMotionRectangle(self, motionRectangle, pixelDelta):
        from ab.org.allbinary.media.image.comparison.pixel.PixelDelta import PixelDelta
        isPixelLeftOfTheRectangle = False
        if motionRectangle.getRectangle().y > pixelDelta.getPoint().getY():
            raise Exception("PixelAboveTheRectangle")
        if motionRectangle.getRectangle().x > pixelDelta.getPoint().getX():
            isPixelLeftOfTheRectangle = True
        if not (isPixelLeftOfTheRectangle):
            return self.isPixelDeltaLikelyPartOfMotionRectangle(motionRectangle, pixelDelta)
        return False
    

    # throws Exception
    @java_hints(motionRectangle="MotionRectangle", pixelDelta="PixelDelta")
    def isPixelDeltaLikelyPartOfMotionRectangle(self, motionRectangle, pixelDelta):
        from ab.org.allbinary.media.image.comparison.pixel.PixelDelta import PixelDelta
        maxX = motionRectangle.getRectangle().x + motionRectangle.getRectangle().width
        maxY = motionRectangle.getRectangle().y + motionRectangle.getRectangle().height
        horizontalDistance = pixelDelta.getPoint().getX() - maxX
        verticalDistance = pixelDelta.getPoint().getY() - maxY
        if horizontalDistance < self.MAX_PIXEL_DISTANCE_THRESHOLD and verticalDistance < self.MAX_PIXEL_DISTANCE_THRESHOLD:
            return True
        return False
# from java.awt.Rectangle import Rectangle
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.media.image.comparison.ImageComparisonResult import ImageComparisonResult
# from org.allbinary.media.image.comparison.pixel.PixelDelta import PixelDelta


