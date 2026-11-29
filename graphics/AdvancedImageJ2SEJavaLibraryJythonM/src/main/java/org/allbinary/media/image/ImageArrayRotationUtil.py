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


class ImageArrayRotationUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.TOTAL_ANGLE = "totalAngle: "

    def __init__(self):
        ImageArrayRotationUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ImageArrayRotationUtil.instance
    

    # throws IOException
    def process(self, imageProcessorInput, input, visitor):
        from ab.org.allbinary.media.image.ImageJ2SERotationUtil import ImageJ2SERotationUtil
        totalAngle = None
        if input == self.commonStrings.UP:
            totalAngle = unicode(-90)
        elif input == self.commonStrings.DOWN:
            totalAngle = unicode(90)
        else:
            totalAngle = unicode(input)
        generatedBufferedImage = None
        bufferedImageArray = imageProcessorInput.getBufferedImageArray()
        for index in range(0, len(bufferedImageArray)):
            self.logUtil.putF(self.TOTAL_ANGLE + unicode(totalAngle), self, self.commonStrings.RUN)
            generatedBufferedImage = ImageJ2SERotationUtil.getInstance().getRotatedImage(bufferedImageArray[index], int(totalAngle))
            visitor.visit(generatedBufferedImage, input, index)
# from java.awt.image.BufferedImage import BufferedImage
# from java.io.IOException import IOException
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _ImageArrayRotationUtil_instance():
    return ImageArrayRotationUtil()

lazy_static(ImageArrayRotationUtil, "instance", _ImageArrayRotationUtil_instance)

