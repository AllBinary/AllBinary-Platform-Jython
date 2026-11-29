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



class MotionRectangles(object):

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "rectangleVector" not in vars(self): self.rectangleVector = None
        if "imageComparisonResult" not in vars(self): self.imageComparisonResult = None
        self.MAX_PIXEL_DISTANCE_THRESHOLD = 2
    

    def __init__(self, name, imageComparisonResult):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.media.image.comparison.ImageComparisonResult import ImageComparisonResult
        MotionRectangles._init_fields(self)
        self.name = name
        self.setImageComparisonResult(imageComparisonResult)
        self.setVector(BasicArrayListD())
    

    def getVector(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.rectangleVector
    

    def setVector(self, rectangleVector):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.rectangleVector = rectangleVector
    

    def getName(self):
        return self.name
    

    def getImageComparisonResult(self):
        from ab.org.allbinary.media.image.comparison.ImageComparisonResult import ImageComparisonResult
        return self.imageComparisonResult
    

    def setImageComparisonResult(self, imageComparisonResult):
        from ab.org.allbinary.media.image.comparison.ImageComparisonResult import ImageComparisonResult
        self.imageComparisonResult = imageComparisonResult
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.media.image.comparison.ImageComparisonResult import ImageComparisonResult


