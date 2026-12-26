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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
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
    @java_hints(imageProcessorInput="ImageProcessorInput", input="str", visitor="ImageProcessedVisitor")
    def process(self, imageProcessorInput, input, visitor):
        from ab.org.allbinary.media.image.ImageJ2SERotationUtil import ImageJ2SERotationUtil
        totalAngle = None
        if input == self.commonStrings.UP:
            totalAngle = (-90)
        elif input == self.commonStrings.DOWN:
            totalAngle = (90)
        else:
            totalAngle = int(input)
        generatedBufferedImage = None
        bufferedImageArray = imageProcessorInput.getBufferedImageArray()
        for index in range(0, len(bufferedImageArray)):
            self.logUtil.putF((self.TOTAL_ANGLE if self.TOTAL_ANGLE is not None else "null") + java_str(totalAngle), self, self.commonStrings.RUN)
            generatedBufferedImage = ImageJ2SERotationUtil.getInstance().getRotatedImage(bufferedImageArray[index], int(totalAngle))
            visitor.visit(generatedBufferedImage, input, index)
# from java.awt.image.BufferedImage import BufferedImage
# from java.io.IOException import IOException
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _ImageArrayRotationUtil_instance():
    return ImageArrayRotationUtil()

lazy_static(ImageArrayRotationUtil, "instance", _ImageArrayRotationUtil_instance)

