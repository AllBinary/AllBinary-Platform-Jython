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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageUnifierUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.imageUtil = ImageUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return ImageUnifierUtil.instance
    

    def __init__(self):
        ImageUnifierUtil._init_fields(self)
    

    def getDefaultConfiguration(self):
        ge = GraphicsEnvironment.getLocalGraphicsEnvironment()
        gd = ge.getDefaultScreenDevice()
        return gd.getDefaultConfiguration()
    

    def getImage(self, bufferedImageArray, imageUnifierProperties):
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        newBufferedImage = self.imageUtil.create(imageUnifierProperties.getWidth(), imageUnifierProperties.getHeight())
        commonLabels = CommonLabels.getInstance()
        self.logUtil.putF("Setting Image - " + unicode(commonLabels.WIDTH_LABEL) + unicode(newBufferedImage.getWidth()) + unicode(commonLabels.HEIGHT_LABEL) + unicode(newBufferedImage.getHeight()), self, "getImage")
        g = newBufferedImage.createGraphics()
        columnIndex = 0
        rowIndex = 0
        for index in range(0, len(bufferedImageArray)):
            columnIndex = columnIndex + 1
            x = int(imageUnifierProperties.getImageUnifierCell().getWidth()) * (columnIndex - 1)
            y = int(imageUnifierProperties.getImageUnifierCell().getHeight()) * rowIndex
            self.logUtil.putF("Adding Image: " + unicode(index) + " x: " + unicode(x) + " y: " + unicode(y), self, "getImage")
            g.drawImage(bufferedImageArray[index], x, y, int(imageUnifierProperties.getImageUnifierCell().getWidth()), int(imageUnifierProperties.getImageUnifierCell().getHeight()), None)
            totalColumnsMinusOne = (int(imageUnifierProperties.getColumns()) - 1)
            if columnIndex > totalColumnsMinusOne:
                rowIndex += 1
                columnIndex = 0
        g.dispose()
        return newBufferedImage
# from java.awt.GraphicsEnvironment import GraphicsEnvironment
# from java.awt.GraphicsDevice import GraphicsDevice
# from java.awt.GraphicsConfiguration import GraphicsConfiguration
# from java.awt.Graphics2D import Graphics2D
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonLabels import CommonLabels
from ab.org.allbinary.media.image.ImageUtil import ImageUtil


def _ImageUnifierUtil_instance():
    return ImageUnifierUtil()

lazy_static(ImageUnifierUtil, "instance", _ImageUnifierUtil_instance)

