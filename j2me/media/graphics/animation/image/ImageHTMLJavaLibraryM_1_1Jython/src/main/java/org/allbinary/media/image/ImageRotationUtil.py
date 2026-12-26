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

import math
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageRotationUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return ImageRotationUtil.instance
    

    def __init__(self):
        pass
    

    @java_hints(originalImage="Image", image="Image", totalAngle="int")
    def rotateImage(self, originalImage, image, totalAngle):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.microemu.device.playn.PlaynMutableImage import PlaynMutableImage
        from ab.playn.core.CanvasImage import CanvasImage
        from ab.playn.core.CanvasSurface import CanvasSurface
        if java_predicate(image, "isMutable"):
            htmlImage = image
            canvasImage = htmlImage.getImage()
            canvasSurface = htmlImage.getCanvasSurface(canvasImage)
            canvasSurface.translate(java_divide(originalImage.getWidth(), 2), java_divide(originalImage.getHeight(), 2))
            image2 = self.rotateImageCanvasSurface(originalImage, image, canvasSurface, totalAngle)
            self.drawImage(originalImage, image, canvasSurface)
            return image2
        else:
            return None
    

    @java_hints(originalImage="Image", image="Image", canvasSurface="CanvasSurface", totalAngle="int")
    def rotateImageCanvasSurfaceClear(self, originalImage, image, canvasSurface, totalAngle):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.playn.core.CanvasSurface import CanvasSurface
        if java_predicate(image, "isMutable"):
            canvasSurface.translate(java_divide(-originalImage.getWidth(), 2), java_divide(-originalImage.getHeight(), 2))
            canvasSurface.clear()
            canvasSurface.translate(java_divide(originalImage.getWidth(), 2), java_divide(originalImage.getHeight(), 2))
            return self.rotateImageCanvasSurface(originalImage, image, canvasSurface, totalAngle)
        else:
            return None
    

    @java_hints(originalImage="Image", image="Image", canvasSurface="CanvasSurface", totalAngle="int")
    def rotateImageCanvasSurface(self, originalImage, image, canvasSurface, totalAngle):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.playn.core.CanvasSurface import CanvasSurface
        if java_predicate(image, "isMutable"):
            canvasSurface.rotate(math.radians(totalAngle))
            return image
        else:
            return None
    

    @java_hints(originalImage="Image", image="Image", canvasSurface="CanvasSurface")
    def drawImage(self, originalImage, image, canvasSurface):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.microemu.device.playn.PlaynImmutableImage import PlaynImmutableImage
        from ab.org.microemu.device.playn.PlaynMutableImage import PlaynMutableImage
        from ab.playn.core.CanvasSurface import CanvasSurface
        from ab.playn.core.CoreImage import CoreImage
        originalPlayNImage = None
        if java_predicate(originalImage, "isMutable"):
            originalHTMLImage = originalImage
            originalPlayNImage = originalHTMLImage.getImage()
        else:
            originalHTMLImage = originalImage
            originalPlayNImage = originalHTMLImage.getImage()
        canvasSurface.drawImage(originalPlayNImage, java_divide(-originalImage.getWidth(), 2), java_divide(-originalImage.getHeight(), 2))
    

    # throws Exception
    @java_hints(originalImage="Image", rotationInDegrees="int")
    def createRotatedImage(self, originalImage, rotationInDegrees):
        from ab.org.allbinary.media.image.ImageCreationUtil import ImageCreationUtil
        from ab.javax.microedition.lcdui.Image import Image
        image = ImageCreationUtil.getInstance().createImageWH(originalImage.getWidth(), originalImage.getHeight())
        rotatedImage = self.rotateImage(originalImage, image, rotationInDegrees)
        if rotatedImage is None:
            raise Exception("Not Mutable")
        return rotatedImage
# from javax.microedition.lcdui.Image import Image
# from org.microemu.device.playn.PlaynImmutableImage import PlaynImmutableImage
# from org.microemu.device.playn.PlaynMutableImage import PlaynMutableImage
# from playn.core.CanvasImage import CanvasImage
# from playn.core.CanvasSurface import CanvasSurface
# from playn.core.CoreImage import CoreImage


def _ImageRotationUtil_instance():
    return ImageRotationUtil()

lazy_static(ImageRotationUtil, "instance", _ImageRotationUtil_instance)

