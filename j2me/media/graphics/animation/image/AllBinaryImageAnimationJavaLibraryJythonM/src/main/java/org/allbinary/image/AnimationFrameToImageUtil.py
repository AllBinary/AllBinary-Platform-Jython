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
# package org.allbinary.image

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class AnimationFrameToImageUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return AnimationFrameToImageUtil.instance
    

    # throws Exception
    def getInstanceTranslate(self, width, height, animationInterface):
        from ab.org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.Animation import Animation
        image = GameFeatureImageCacheFactory.getInstance().get(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(AnimationFrameToImageUtil.instance)), (int((width * 3)) >> (int(1) & 31)), (int((height * 3)) >> (int(1) & 31)))
        graphics = image.getGraphics()
        tranlateX = (int(width) >> (int(2) & 31))
        tranlateY = (int(height) >> (int(2) & 31))
        graphics.translate(tranlateX, tranlateY)
        animationInterface.paintXY(graphics, 0, 0)
        graphics.translate(-tranlateX, -tranlateY)
        return image
    

    # throws Exception
    def getInstanceWH(self, width, height, animationInterface):
        from ab.org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.Animation import Animation
        image = GameFeatureImageCacheFactory.getInstance().get(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(AnimationFrameToImageUtil.instance)), width, height)
        graphics = image.getGraphics()
        animationInterface.paintXY(graphics, 0, 0)
        return image
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.Animation import Animation


def _AnimationFrameToImageUtil_instance():
    return AnimationFrameToImageUtil()

lazy_static(AnimationFrameToImageUtil, "instance", _AnimationFrameToImageUtil_instance)

