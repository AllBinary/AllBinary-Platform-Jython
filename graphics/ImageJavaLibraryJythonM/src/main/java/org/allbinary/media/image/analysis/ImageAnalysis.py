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

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageAnalysis(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return ImageAnalysis.instance
    

    def __init__(self):
        ImageAnalysis._init_fields(self)
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(bufferedImageArray="list[BufferedImage]", colorRangeInterface="ColorRangeInterface")
    def process_j2_1(self, bufferedImageArray, colorRangeInterface):
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        self.logUtil.putF((_js if [_js for _js in (CommonLabels.getInstance().START,)][0] is not None else "null") + (_js if [_js for _js in (unicode(colorRangeInterface),)][0] is not None else "null"), self, commonStrings.PROCESS)
        imageAnalysisResultsArray = [None] * (len(bufferedImageArray))
        for index in range(0, len(bufferedImageArray)):
            imageAnalysisResultsArray[index] = getattr(ImageAnalysis, "process_j2_2", ImageAnalysis.process)(bufferedImageArray[index], colorRangeInterface)
        return imageAnalysisResultsArray
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @staticmethod
    @java_hints(bufferedImage="BufferedImage", colorRangeInterface="ColorRangeInterface")
    def process_j2_2(bufferedImage, colorRangeInterface):
        from ab.org.allbinary.media.image.analysis.ImageAnalysisResults import ImageAnalysisResults
        from ab.org.allbinary.graphics.color.ColorCacheFactory import ColorCacheFactory
        from ab.org.allbinary.graphics.color.ColorCacheable import ColorCacheable
        imageAnalysisResults = ImageAnalysisResults()
        redTotal = 0
        greenTotal = 0
        blueTotal = 0
        for indexY in range(0, bufferedImage.getHeight()):
            for indexX in range(0, bufferedImage.getWidth()):
                keyInteger = int(bufferedImage.getRGB(indexX, indexY))
                colorCacheable = ColorCacheFactory.getInstance().get(keyInteger)
                color = colorCacheable.getColor()
                ImageAnalysis.processColorRangeResults(imageAnalysisResults, colorRangeInterface, color)
                ImageAnalysis.processImageColorResults(imageAnalysisResults.getImageColorResults(), colorRangeInterface, color)
                redTotal += color.getRed()
                greenTotal += color.getGreen()
                blueTotal += color.getBlue()
        totalPixels = imageAnalysisResults.getImageColorRangeResults().getTotalPixelsChecked()
        colorAverage = imageAnalysisResults.getImageColorResults().getColorAverage()
        colorAverage.setAvgRed((float(redTotal) / float(totalPixels) if float(totalPixels) else java_fdiv(float(redTotal), float(totalPixels))))
        colorAverage.setAvgGreen((float(greenTotal) / float(totalPixels) if float(totalPixels) else java_fdiv(float(greenTotal), float(totalPixels))))
        colorAverage.setAvgBlue((float(blueTotal) / float(totalPixels) if float(totalPixels) else java_fdiv(float(blueTotal), float(totalPixels))))
        return imageAnalysisResults

    def process(self, *args):
        if len(args) == 2 and True and (args[0] is None or isinstance(args[0], list)) and (args[1] is None or any(base.__name__ == "ColorRangeInterface" for base in type(args[1]).__mro__)):
            return ImageAnalysis.__dict__["process_j2_1"].__get__(self, ImageAnalysis)(*args)
        if len(args) == 2:
            return ImageAnalysis.__dict__["process_j2_2"].__get__(self, ImageAnalysis)(*args)
        implementation = ImageAnalysis.__dict__.get("process_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ImageAnalysis)(*args)
        return super(ImageAnalysis, self).process(*args)
    

    @staticmethod
    @java_hints(imageAnalysisResults="ImageAnalysisResults", colorRangeInterface="ColorRangeInterface", color="Color")
    def processColorRangeResults(imageAnalysisResults, colorRangeInterface, color):
        if colorRangeInterface.isInRange(color):
            imageAnalysisResults.getImageColorRangeResults().addMatchingPixelsChecked()
        else:
            pass
        imageAnalysisResults.getImageColorRangeResults().addTotalPixelsChecked()
    

    @staticmethod
    @java_hints(imageColorResults="ImageColorResults", colorRangeInterface="ColorRangeInterface", color="Color")
    def processImageColorResults(imageColorResults, colorRangeInterface, color):
        if color.getRed() < imageColorResults.getColorRange().getMinRed():
            imageColorResults.getColorRange().setMinRed(color.getRed())
        if color.getGreen() < imageColorResults.getColorRange().getMinGreen():
            imageColorResults.getColorRange().setMinGreen(color.getGreen())
        if color.getBlue() < imageColorResults.getColorRange().getMinBlue():
            imageColorResults.getColorRange().setMinBlue(color.getBlue())
        if color.getRed() > imageColorResults.getColorRange().getMaxRed():
            imageColorResults.getColorRange().setMaxRed(color.getRed())
        if color.getGreen() > imageColorResults.getColorRange().getMaxGreen():
            imageColorResults.getColorRange().setMaxGreen(color.getGreen())
        if color.getBlue() > imageColorResults.getColorRange().getMaxBlue():
            imageColorResults.getColorRange().setMaxBlue(color.getBlue())
# from java.awt.Color import Color
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.graphics.color.ColorCacheFactory import ColorCacheFactory
# from org.allbinary.graphics.color.ColorCacheable import ColorCacheable
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings


def _ImageAnalysis_instance():
    return ImageAnalysis()

lazy_static(ImageAnalysis, "instance", _ImageAnalysis_instance)

