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
# package org.allbinary.animation.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.animation.image.ScaleBaseProcessor import ScaleBaseProcessor


@java_inherited_overloads
class ScaleProcessor(ScaleBaseProcessor):
    instanceC = None
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("imageScaleUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.media.image.ImageScaleUtil import ImageScaleUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.imageScaleUtil = ImageScaleUtil.getInstance()

    def __init__(self):
        ScaleProcessor._java_defaults(self)
        super(ScaleProcessor, self).__init__()
        ScaleProcessor._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ScaleProcessor.instanceC
    

    @java_hints(originalImage="Image", originalImageArray="list[Image]", ximageToShowArray="list[Image]", unused="int", scaleX="float", scaleY="float", maxScaleX="float", maxScaleY="float")
    def update(self, originalImage, originalImageArray, ximageToShowArray, unused, scaleX, scaleY, maxScaleX, maxScaleY):
        from ab.javax.microedition.lcdui.Image import Image
        try:
            self.imageScaleUtil.scale2(originalImage, originalImageArray, ximageToShowArray, unused, scaleX, scaleY, maxScaleX, maxScaleY)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.UPDATE, e)
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.media.image.ImageScaleUtil import ImageScaleUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _ScaleProcessor_instanceC():
    return ScaleProcessor()

lazy_static(ScaleProcessor, "instanceC", _ScaleProcessor_instanceC)

