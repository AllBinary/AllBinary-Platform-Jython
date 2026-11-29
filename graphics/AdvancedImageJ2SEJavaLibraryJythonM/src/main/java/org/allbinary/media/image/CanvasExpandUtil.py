# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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


class CanvasExpandUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.logUtil = LogUtil.getInstance()
        self.stringUtil = StringUtil.getInstance()

    def __init__(self):
        CanvasExpandUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return CanvasExpandUtil.instance
    

    # throws Exception
    def process(self, imageProcessorInput, increaseX, increaseY, visitor):
        from ab.org.allbinary.media.image.ImageUtil import ImageUtil
        imageUtil = ImageUtil.getInstance()
        bufferedImageArray = imageProcessorInput.getBufferedImageArray()
        subBufferedImageArray = [None] * (len(bufferedImageArray))
        size = len(bufferedImageArray)
        bufferedImage = None
        for index in range(0, size):
            bufferedImage = bufferedImageArray[index]
            subBufferedImageArray[index] = imageUtil.createBufferedImage(bufferedImage, bufferedImage.getWidth() + increaseX, bufferedImage.getHeight() + increaseY, False)
            visitor.visit(subBufferedImageArray[index], self.stringUtil.EMPTY_STRING, index)
# from java.awt.image.BufferedImage import BufferedImage
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringUtil import StringUtil


def _CanvasExpandUtil_instance():
    return CanvasExpandUtil()

lazy_static(CanvasExpandUtil, "instance", _CanvasExpandUtil_instance)

