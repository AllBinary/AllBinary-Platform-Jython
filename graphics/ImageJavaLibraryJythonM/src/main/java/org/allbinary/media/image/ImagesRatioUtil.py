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
# package org.allbinary.media.image

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImagesRatioUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.imageUtil = ImageUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return ImagesRatioUtil.instance
    

    def __init__(self):
        ImagesRatioUtil._init_fields(self)
    

    def isEqual(self, bufferedImageArray, totalImages):
        end = totalImages
        if len(bufferedImageArray) < totalImages:
            end = len(bufferedImageArray)
        ratio = (float(bufferedImageArray[0].getWidth()) / bufferedImageArray[0].getHeight())
        for index in range(1, end):
            if ratio != (float(bufferedImageArray[index].getWidth()) / bufferedImageArray[index].getHeight()):
                return False
        return True
    

    def getAverage(self, bufferedImageArray, totalImages):
        ratio = 0.0
        end = totalImages
        if len(bufferedImageArray) < totalImages:
            end = len(bufferedImageArray)
        for index in range(0, end):
            ratio += (float(bufferedImageArray[index].getWidth()) / bufferedImageArray[index].getHeight())
        return (ratio / float(end))
    

    # throws Exception
    def fudge_j2(self, bufferedImage, ratio):
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        imageRatio = (float(bufferedImage.getWidth()) / bufferedImage.getHeight())
        point = Point()
        newHeight = bufferedImage.getHeight()
        newWidth = bufferedImage.getWidth()
        if ratio > imageRatio:
            newWidth = int((float(bufferedImage.getHeight()) * ratio))
            point.x = java_divide((newWidth - bufferedImage.getWidth()), 2)
        else:
            newHeight = int((float(bufferedImage.getWidth()) / ratio))
            point.y = java_divide((newHeight - bufferedImage.getHeight()), 2)
        commonLabels = CommonLabels.getInstance()
        self.logUtil.putF(unicode(commonLabels.WIDTH_LABEL + bufferedImage.getWidth()) + " newWidth: " + unicode(newWidth) + unicode(commonLabels.HEIGHT_LABEL) + unicode(bufferedImage.getHeight()) + " newHeight: " + unicode(newHeight) + " needed ratio: " + unicode((float(newWidth) / float(newHeight))), self, "fudge")
        newBufferedImage = self.imageUtil.create(newWidth, newHeight)
        g = newBufferedImage.createGraphics()
        if point.x > 0:
            firstColumnBufferedImage = bufferedImage.getSubimage(0, 0, 1, bufferedImage.getHeight())
            lastColumnBufferedImage = bufferedImage.getSubimage(bufferedImage.getWidth() - 1, 0, 1, bufferedImage.getHeight())
            self.logUtil.putF("Draw some columns to fill in gap", self, "fudge")
            for index in range(0, point.x):
                g.drawImage(firstColumnBufferedImage, index, 0, None)
                g.drawImage(lastColumnBufferedImage, newWidth - index, 0, None)
        if point.y > 0:
            firstRowBufferedImage = bufferedImage.getSubimage(0, 0, bufferedImage.getWidth(), 1)
            lastRowBufferedImage = bufferedImage.getSubimage(0, bufferedImage.getHeight() - 1, bufferedImage.getWidth(), 1)
            self.logUtil.putF("Draw some rows to fill in gap", self, "fudge")
            for index in range(0, point.y):
                g.drawImage(firstRowBufferedImage, 0, index, None)
                g.drawImage(lastRowBufferedImage, 0, newHeight - index, None)
        g.drawImage(bufferedImage, point.x, point.y, bufferedImage.getWidth(), bufferedImage.getHeight(), None)
        return newBufferedImage
    

    # throws Exception
    def fudge_j3(self, bufferedImageArray, totalImages, ratio):
        end = totalImages
        if len(bufferedImageArray) < totalImages:
            end = len(bufferedImageArray)
        fudgedBufferedImageArray = [None] * (end)
        for index in range(0, end):
            fudgedBufferedImageArray[index] = self.fudge(bufferedImageArray[index], ratio)
        return fudgedBufferedImageArray

    def fudge(self, *args):
        implementation = ImagesRatioUtil.__dict__.get("fudge_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ImagesRatioUtil)(*args)
        return super(ImagesRatioUtil, self).fudge(*args)
# from java.awt.Point import Point
# from java.awt.Graphics2D import Graphics2D
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonLabels import CommonLabels
from ab.org.allbinary.media.image.ImageUtil import ImageUtil


def _ImagesRatioUtil_instance():
    return ImagesRatioUtil()

lazy_static(ImagesRatioUtil, "instance", _ImagesRatioUtil_instance)

