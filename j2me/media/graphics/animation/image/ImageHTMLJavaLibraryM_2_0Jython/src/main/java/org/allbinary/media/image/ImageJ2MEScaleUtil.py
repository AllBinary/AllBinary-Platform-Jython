# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2023 AllBinary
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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageJ2MEScaleUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return ImageJ2MEScaleUtil.instance
    

    def __init__(self):
        ImageJ2MEScaleUtil._init_fields(self)
    

    # throws Exception
    def scaleArray(self, images, width, height):
        from ab.javax.microedition.lcdui.Image import Image
        scaledImages = [None] * (len(images))
        index = len(images)
        while True:
            index = index - 1
            if not (index >= 0): break
            scaledImages[index] = self.scale(images[index], width, height)
        return scaledImages
    

    # throws Exception
    def scale(self, image, width, height):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.microemu.device.playn.PlaynImmutableImage import PlaynImmutableImage
        from ab.org.microemu.device.playn.PlaynMutableImage import PlaynMutableImage
        from ab.playn.core.Canvas import Canvas
        from ab.playn.core.CoreImage import CoreImage
        from ab.playn.core.ImageImpl import ImageImpl
        from ab.playn.core.PlayN import PlayN
        from ab.playn.html.HtmlGraphics import HtmlGraphics
        from ab.playn.html.HtmlImage import HtmlImage
        originalPlayNImage = None
        if java_predicate(image, "isMutable"):
            originalHTMLImage = image
            originalPlayNImage = originalHTMLImage.getImage()
        else:
            originalHTMLImage = image
            originalPlayNImage = originalHTMLImage.getImage()
        scaledImage = Image.createImageWH(width, height)
        htmlImage = scaledImage
        scaledPlayNImage = htmlImage.getImage()
        canvas = (PlayN.getInstance().graphics()).get(scaledPlayNImage)
        canvas.drawScale(originalPlayNImage, 0, 0, scaledImage.getWidth(), scaledImage.getHeight(), 0, 0, image.getWidth(), image.getHeight())
        return scaledImage
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.microemu.device.playn.PlaynImmutableImage import PlaynImmutableImage
# from org.microemu.device.playn.PlaynMutableImage import PlaynMutableImage
# from playn.core.Canvas import Canvas
# from playn.core.CoreImage import CoreImage
# from playn.core.ImageImpl import ImageImpl
# from playn.core.PlayN import PlayN
# from playn.html.HtmlGraphics import HtmlGraphics
# from playn.html.HtmlImage import HtmlImage


def _ImageJ2MEScaleUtil_instance():
    return ImageJ2MEScaleUtil()

lazy_static(ImageJ2MEScaleUtil, "instance", _ImageJ2MEScaleUtil_instance)

