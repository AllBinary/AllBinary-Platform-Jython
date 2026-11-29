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


class PaintableToImageUtil(object):
    instance = None
    

    # throws Exception
    @staticmethod
    def getImage(paintableInterface, width, height):
        from ab.org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.paint.PaintableInterface import PaintableInterface
        image = GameFeatureImageCacheFactory.getInstance().get(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(PaintableToImageUtil.instance)), width, height)
        graphics = image.getGraphics()
        paintableInterface.paint(graphics)
        return image
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.graphics.paint.PaintableInterface import PaintableInterface


def _PaintableToImageUtil_instance():
    return PaintableToImageUtil()

lazy_static(PaintableToImageUtil, "instance", _PaintableToImageUtil_instance)

