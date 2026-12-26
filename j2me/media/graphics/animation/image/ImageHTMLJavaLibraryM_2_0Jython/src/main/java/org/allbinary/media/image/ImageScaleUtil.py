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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageScaleUtil(object):
    instance = None

    def _init_fields(self):
        from ab.playn.html.HTMLPlaynUtil import HTMLPlaynUtil
        self.playnUtil = HTMLPlaynUtil.getInstance()
    

    @staticmethod
    def getInstance():
        return ImageScaleUtil.instance
    

    def __init__(self):
        ImageScaleUtil._init_fields(self)
    

    # throws Exception
    @java_hints(imageCache="ImageCache", originalImage="Image", scaleNominatorX="float", scaleDenominatorX="float", scaleNominatorY="float", scaleDenominatorY="float", cached="bool")
    def createImage2(self, imageCache, originalImage, scaleNominatorX, scaleDenominatorX, scaleNominatorY, scaleDenominatorY, cached):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.ImageCache import ImageCache
        return self.createImage3(imageCache, originalImage, scaleNominatorX, scaleDenominatorX, scaleNominatorY, scaleDenominatorY, cached, True)
    

    # throws Exception
    @java_hints(imageCache="ImageCache", originalImage="Image", scaleNominatorX="float", scaleDenominatorX="float", scaleNominatorY="float", scaleDenominatorY="float", cached="bool", mutable="bool")
    def createImage3(self, imageCache, originalImage, scaleNominatorX, scaleDenominatorX, scaleNominatorY, scaleDenominatorY, cached, mutable):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.ImageCache import ImageCache
        scaleX = (scaleNominatorX / scaleDenominatorX if scaleDenominatorX else java_fdiv(scaleNominatorX, scaleDenominatorX))
        scaleY = (scaleNominatorY / scaleDenominatorY if scaleDenominatorY else java_fdiv(scaleNominatorY, scaleDenominatorY))
        return self.createImage(imageCache, originalImage, scaleX, scaleY, cached)
    

    # throws Exception
    @java_hints(imageCache="ImageCache", originalImage="Image", scaleX="float", scaleY="float", cached="bool")
    def createImage(self, imageCache, originalImage, scaleX, scaleY, cached):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.image.ImageCache import ImageCache
        return self.createImageInternal(originalImage, scaleX, scaleY)
    

    # throws Exception
    @java_hints(originalImage="Image", scaleX="float", scaleY="float")
    def createImageInternal(self, originalImage, scaleX, scaleY):
        from ab.org.allbinary.media.image.ImageCreationUtil import ImageCreationUtil
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.microemu.device.playn.PlaynImmutableImage import PlaynImmutableImage
        from ab.org.microemu.device.playn.PlaynMutableImage import PlaynMutableImage
        from ab.playn.core.CoreCanvas import CoreCanvas
        from ab.playn.core.CoreImage import CoreImage
        from ab.playn.core.ImageImpl import ImageImpl
        image = ImageCreationUtil.getInstance().createImageWH(int((originalImage.getWidth() * scaleX)), int((originalImage.getHeight() * scaleY)))
        if java_predicate(image, "isMutable"):
            originalPlayNImage = None
            if java_predicate(originalImage, "isMutable"):
                originalHTMLImage = originalImage
                originalPlayNImage = originalHTMLImage.getImage()
            else:
                originalHTMLImage = originalImage
                originalPlayNImage = originalHTMLImage.getImage()
            htmlImage = image
            canvasImage = htmlImage.getImage()
            canvas = self.playnUtil.getCanvas(canvasImage)
            canvas.drawScale(originalPlayNImage, 0.0, 0.0, image.getWidth(), image.getHeight(), 0.0, 0.0, originalImage.getWidth(), originalImage.getHeight())
            return image
        else:
            raise Exception("Not Mutable")
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.image.ImageCache import ImageCache
# from org.microemu.device.playn.PlaynImmutableImage import PlaynImmutableImage
# from org.microemu.device.playn.PlaynMutableImage import PlaynMutableImage
# from playn.core.CoreCanvas import CoreCanvas
# from playn.core.CoreImage import CoreImage
# from playn.core.ImageImpl import ImageImpl
# from playn.html.HTMLPlaynUtil import HTMLPlaynUtil


def _ImageScaleUtil_instance():
    return ImageScaleUtil()

lazy_static(ImageScaleUtil, "instance", _ImageScaleUtil_instance)

