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



class ImageAnalysisResults(object):

    def _init_fields(self):
        if "imageColorRangeResults" not in vars(self): self.imageColorRangeResults = None
        if "imageColorResults" not in vars(self): self.imageColorResults = None
        if "averageAmbientLevel" not in vars(self): self.averageAmbientLevel = 0.0
    

    def __init__(self):
        from ab.org.allbinary.media.image.analysis.ImageColorRangeResults import ImageColorRangeResults
        from ab.org.allbinary.media.image.analysis.ImageColorResults import ImageColorResults
        ImageAnalysisResults._init_fields(self)
        self.imageColorRangeResults = ImageColorRangeResults()
        self.imageColorResults = ImageColorResults()
    

    def getImageColorRangeResults(self):
        return self.imageColorRangeResults
    

    def setImageColorRangeResults(self, imageColorRangeResults):
        self.imageColorRangeResults = imageColorRangeResults
    

    def getAverageAmbientLevel(self):
        return self.averageAmbientLevel
    

    def setAverageAmbientLevel(self, averageAmbientLevel):
        self.averageAmbientLevel = averageAmbientLevel
    

    def getImageColorResults(self):
        return self.imageColorResults
    

    def setImageColorResults(self, imageColorResults):
        self.imageColorResults = imageColorResults


