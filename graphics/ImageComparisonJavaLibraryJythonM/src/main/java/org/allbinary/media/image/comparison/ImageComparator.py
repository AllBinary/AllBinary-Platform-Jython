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
# package org.allbinary.media.image.comparison

from __future__ import absolute_import, division, print_function, unicode_literals

import math


class ImageComparator(object):

    def _init_fields(self):
        if "imageComparatorConstraintsInterface" not in vars(self): self.imageComparatorConstraintsInterface = None
    

    def __init__(self, imageComparatorConstraintsInterface):
        ImageComparator._init_fields(self)
        self.imageComparatorConstraintsInterface = imageComparatorConstraintsInterface
    

    # throws Exception
    def process(self, imageComparisonInfo, point):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.color.ColorCacheFactory import ColorCacheFactory
        from ab.org.allbinary.graphics.color.ColorCacheable import ColorCacheable
        from ab.org.allbinary.logic.util.cache.AutomaticCacheInterface import AutomaticCacheInterface
        from ab.org.allbinary.media.image.comparison.pixel.PixelDeltaFactory import PixelDeltaFactory
        isCollsionWithAvoidRectangles = self.imageComparatorConstraintsInterface.isCollisionWithAvoidRectangles(point)
        if not (isCollsionWithAvoidRectangles):
            rgb1 = imageComparisonInfo.getBufferedImages()[0].getRGB(point.getX(), point.getY())
            rgb2 = imageComparisonInfo.getBufferedImages()[1].getRGB(point.getX(), point.getY())
            automaticCacheInterface = ColorCacheFactory.getInstance()
            colorInteger = unicode(rgb1)
            colorCacheable = automaticCacheInterface.get(colorInteger)
            color = colorCacheable.getColor()
            colorInteger2 = unicode(rgb2)
            colorCacheable2 = automaticCacheInterface.get(colorInteger)
            color2 = colorCacheable.getColor()
            if self.imageComparatorConstraintsInterface.isColorAllowed(0, point, color) or self.imageComparatorConstraintsInterface.isColorAllowed(1, point, color2):
                if abs(rgb1 - rgb2) <= imageComparisonInfo.getTolerance():
                    imageComparisonInfo.pixelsThatMatch += 1
                else:
                    imageComparisonInfo.add(PixelDeltaFactory.getInstance(point.getX(), point.getY(), rgb1, rgb2))
        else:
            imageComparisonInfo.pixelsIgnored += 1
    

    # throws Exception
    def compare_j5(self, bufferedImage1, bufferedImage2, frameOne, frameTwo, tolerance):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        return self.compare(bufferedImage1, bufferedImage2, frameOne, frameTwo, tolerance, StringUtil.getInstance().EMPTY_STRING)
    

    # throws Exception
    def compare_j6(self, bufferedImage1, bufferedImage2, frameOne, frameTwo, tolerance, name):
        from ab.org.allbinary.media.image.comparison.ImageComparisonResult import ImageComparisonResult
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        if bufferedImage1 is None or bufferedImage2 is None:
            raise Exception("Input images must not be null.")
        imageComparisonInfo = ImageComparisonResult(name, bufferedImage1, bufferedImage2, frameOne, frameTwo, tolerance)
        for indexY in range(0, imageComparisonInfo.imageHeight):
            for indexX in range(0, imageComparisonInfo.imageWidth):
                self.process(imageComparisonInfo, PointFactory.getInstance().createXY(indexX, indexY))
                if imageComparisonInfo.getNonMatchingPixelVector().size() > self.imageComparatorConstraintsInterface.getMaxNonMatchingPixelDeltas():
                    break
        return imageComparisonInfo

    def compare(self, *args):
        implementation = ImageComparator.__dict__.get("compare_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ImageComparator)(*args)
        return super(ImageComparator, self).compare(*args)
# from java.awt.Color import Color
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.color.ColorCacheFactory import ColorCacheFactory
# from org.allbinary.graphics.color.ColorCacheable import ColorCacheable
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.util.cache.AutomaticCacheInterface import AutomaticCacheInterface
# from org.allbinary.media.image.comparison.pixel.PixelDeltaFactory import PixelDeltaFactory


