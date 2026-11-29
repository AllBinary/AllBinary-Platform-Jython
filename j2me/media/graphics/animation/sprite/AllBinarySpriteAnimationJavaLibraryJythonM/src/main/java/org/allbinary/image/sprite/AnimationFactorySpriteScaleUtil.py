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
# package org.allbinary.image.sprite

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AnimationFactorySpriteScaleUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.graphics.opengles.OpenGLUtil import OpenGLUtil
        from ab.org.allbinary.image.ImageCacheFactory import ImageCacheFactory
        from ab.org.allbinary.image.opengles.OpenGLESImageExclusionUtil import OpenGLESImageExclusionUtil
        from ab.org.allbinary.logic.math.J2SEMath import J2SEMath
        from ab.org.allbinary.media.image.ImageScaleUtil import ImageScaleUtil
        self.imageCache = ImageCacheFactory.getInstance()
        self.imageScaleUtil = ImageScaleUtil.getInstance()
        self.openGLUtil = OpenGLUtil.getInstance()
        self.j2seMath = J2SEMath.getInstance()
        self.openGLESImageExclusionUtil = OpenGLESImageExclusionUtil.getInstance()

    def __init__(self):
        AnimationFactorySpriteScaleUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AnimationFactorySpriteScaleUtil.instance
    

    # throws Exception
    def createImage(self, image, width, height, scaleWidth, scaleHeight):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.game.Sprite import Sprite
        from ab.org.allbinary.game.layer.SpriteFactory import SpriteFactory
        spriteFactory = SpriteFactory.getInstance()
        sprite = None
        scaledImage = None
        if scaleWidth != 0 and scaleHeight != 0:
            scaleX = (float(scaleWidth)) / (float(width))
            scaleY = (float(scaleHeight)) / (float(height))
            if (scaleX == 1.0 and scaleY == 1.0) or (scaleX == 0.0 or scaleY == 0.0):
                scaledImage = self.openGLUtil.addImage(image)
                sprite = spriteFactory.createSprite(scaledImage, width, height)
            else:
                if self.openGLESImageExclusionUtil.isCustomScaling(image):
                    width2 = self.j2seMath.round(float((scaleWidth)) - 0.5)
                    height2 = self.j2seMath.round(float((scaleHeight)) - 0.5)
                    multiplesOf16Width = int(width2 / 16)
                    by16Width = multiplesOf16Width * 16
                    scaleX = (float(by16Width)) / float(width)
                    multiplesOf16Height = int(height2 / 16)
                    by16Height = multiplesOf16Height * 16
                    scaleY = (float(by16Height)) / float(height)
                    if scaleWidth < width:
                        scaleX = scaleX * 2.35
                    if scaleHeight < height:
                        scaleY = scaleY * 2.35
                scaledImage = self.imageScaleUtil.createImage2(self.imageCache, image, scaleX, 1.0, scaleY, 1.0, True)
                sprite = spriteFactory.createSprite(scaledImage, int((float(width) * scaleX)), int((float(height) * scaleY)))
        else:
            scaledImage = self.openGLUtil.addImage(image)
            sprite = spriteFactory.createSprite(scaledImage, width, height)
        return sprite
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.game.Sprite import Sprite
# from org.allbinary.game.layer.SpriteFactory import SpriteFactory
# from org.allbinary.graphics.opengles.OpenGLUtil import OpenGLUtil
# from org.allbinary.image.ImageCache import ImageCache
# from org.allbinary.image.ImageCacheFactory import ImageCacheFactory
# from org.allbinary.image.opengles.OpenGLESImageExclusionUtil import OpenGLESImageExclusionUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.math.J2SEMath import J2SEMath
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.media.image.ImageScaleUtil import ImageScaleUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings


def _AnimationFactorySpriteScaleUtil_instance():
    return AnimationFactorySpriteScaleUtil()

lazy_static(AnimationFactorySpriteScaleUtil, "instance", _AnimationFactorySpriteScaleUtil_instance)

