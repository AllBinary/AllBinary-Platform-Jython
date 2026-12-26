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
# package org.allbinary.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AnimationFactoryImageScaleUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.media.image.ImageJ2MEScaleUtil import ImageJ2MEScaleUtil
        self.imageScaleUtil = ImageJ2MEScaleUtil.getInstance()

    def __init__(self):
        AnimationFactoryImageScaleUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AnimationFactoryImageScaleUtil.instance
    

    # throws Exception
    @java_hints(image="Image", width="int", height="int", scaleWidth="int", scaleHeight="int")
    def createImage(self, image, width, height, scaleWidth, scaleHeight):
        from ab.javax.microedition.lcdui.Image import Image
        scaledImage = None
        if scaleWidth != 0 and scaleHeight != 0:
            scaleX = java_fdiv((float(scaleWidth)), (float(width)))
            scaleY = java_fdiv((float(scaleHeight)), (float(height)))
            if (scaleX == 1.0 and scaleY == 1.0) or (scaleX == 0.0 or scaleY == 0.0):
                scaledImage = image
            else:
                scaledWidth = java_d2i((scaleX * float(width)))
                scaledHeight = java_d2i((scaleY * float(height)))
                scaledImage = self.imageScaleUtil.scale(image, scaledWidth, scaledHeight)
        else:
            scaledImage = image
        return scaledImage
    

    # throws Exception
    @java_hints(baseImageAnimationFactory="BaseImageAnimationFactory")
    def processAdjust(self, baseImageAnimationFactory):
        from ab.org.allbinary.animation.image.AnimationFactoryInitializationVisitor import AnimationFactoryInitializationVisitor
        from ab.org.allbinary.animation.image.BaseImageAnimationFactory import BaseImageAnimationFactory
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        scaleProperties = baseImageAnimationFactory.getScalePropertiesP()
        if scaleProperties.scaleWidth != 0 and scaleProperties.scaleHeight != 0:
            animationFactoryInitializationVisitor = baseImageAnimationFactory.getAnimationFactoryInitializationVisitorP()
            scaleX = java_fdiv((float(scaleProperties.scaleWidth)), (float(animationFactoryInitializationVisitor.width)))
            scaleY = java_fdiv((float(scaleProperties.scaleHeight)), (float(animationFactoryInitializationVisitor.height)))
            if (scaleX == 1.0 and scaleY == 1.0) or (scaleX == 0.0 or scaleY == 0.0):
                pass
            else:
                animationFactoryInitializationVisitor.dx = java_d2i((float(animationFactoryInitializationVisitor.originalDx) * scaleX))
                animationFactoryInitializationVisitor.dy = java_d2i((float(animationFactoryInitializationVisitor.originalDy) * scaleY))
        else:
            pass
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.image.AnimationFactoryInitializationVisitor import AnimationFactoryInitializationVisitor
# from org.allbinary.animation.image.BaseImageAnimationFactory import BaseImageAnimationFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.media.ScaleProperties import ScaleProperties
# from org.allbinary.media.image.ImageJ2MEScaleUtil import ImageJ2MEScaleUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings


def _AnimationFactoryImageScaleUtil_instance():
    return AnimationFactoryImageScaleUtil()

lazy_static(AnimationFactoryImageScaleUtil, "instance", _AnimationFactoryImageScaleUtil_instance)

