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
# package org.allbinary.animation.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.image.ImageBaseRotationAnimation import ImageBaseRotationAnimation


@java_inherited_overloads
class AllBinaryHTMLImageRotationAnimation(ImageBaseRotationAnimation):
    def _java_defaults(self):
        vars(self).setdefault("imageRotationUtil", None)
        vars(self).setdefault("imageModifierUtil", None)
        vars(self).setdefault("originalImage", None)
        vars(self).setdefault("twoImages", None)
        vars(self).setdefault("canvasSurfaceArray", None)
        vars(self).setdefault("imageToShow", None)
        vars(self).setdefault("bufferedImageIndex", 0)
        vars(self).setdefault("alphaProcessor", None)

    def _init_fields(self):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.media.image.ImageModifierUtil import ImageModifierUtil
        from ab.org.allbinary.media.image.ImageRotationUtil import ImageRotationUtil
        from ab.playn.core.CoreCanvas import CoreCanvas
        self.imageRotationUtil = ImageRotationUtil.getInstance()
        self.imageModifierUtil = ImageModifierUtil.getInstanceOrCreate()
        if "originalImage" not in vars(self): self.originalImage = None
        self.twoImages = [None] * (2)
        self.canvasSurfaceArray = [None] * (2)
        if "imageToShow" not in vars(self): self.imageToShow = None
        if "bufferedImageIndex" not in vars(self): self.bufferedImageIndex = 0
        self.alphaProcessor = AlphaBaseProcessor.getInstance()
    

    @java_hints(originalImage="Image", image="Image", angleInfo="AngleInfo", totalAngle="int", animationBehavior="AnimationBehavior")
    def __init__(self, originalImage, image, angleInfo, totalAngle, animationBehavior):
        AllBinaryHTMLImageRotationAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.media.image.ImageCopyUtil import ImageCopyUtil
        super(AllBinaryHTMLImageRotationAnimation, self).__init__(image, angleInfo, totalAngle, animationBehavior)
        AllBinaryHTMLImageRotationAnimation._init_fields(self)
        self.originalImage = originalImage
        self.imageToShow = image
        self.twoImages[0] = image
        self.twoImages.__setitem__(1, ImageCopyUtil.getInstance().createImage(image))
        self.canvasSurfaceArray.__setitem__(0, self.getCanvasSurface(self.twoImages[0]))
        self.canvasSurfaceArray.__setitem__(1, self.getCanvasSurface(self.twoImages[1]))
    

    @java_hints(image="Image")
    def getCanvasSurface(self, image):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.microemu.device.playn.PlaynMutableImage import PlaynMutableImage
        from ab.playn.core.CoreCanvas import CoreCanvas
        from ab.playn.core.ImageImpl import ImageImpl
        from ab.playn.core.PlayN import PlayN
        from ab.playn.html.HtmlGraphics import HtmlGraphics
        from ab.playn.html.HtmlImage import HtmlImage
        htmlImage = image
        canvasImage = htmlImage.getImage()
        playN = PlayN.getInstance()
        htmlGraphics = playN.graphics()
        canvas = htmlGraphics.get(canvasImage)
        canvas.translate(java_divide(self.originalImage.getWidth(), 2), java_divide(self.originalImage.getHeight(), 2))
        return canvas
    

    @java_hints(basicColor="BasicColor")
    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        changed = False
        if self.getBasicColorP() is None or int(self.getBasicColorP()) != int(basicColor):
            changed = True
        java_super_call(super(AllBinaryHTMLImageRotationAnimation, self), "setBasicColorP", basicColor)
        if changed:
            self.updateImage()
    

    @java_hints(alpha="int")
    def setAlpha(self, alpha):
        from ab.org.allbinary.animation.image.AlphaProcessor import AlphaProcessor
        changed = False
        if self.alphaP != alpha:
            changed = True
        java_super_call(super(AllBinaryHTMLImageRotationAnimation, self), "setAlpha", alpha)
        if changed:
            self.alphaProcessor = AlphaProcessor.getInstance()
            self.updateImage()
    

    def nextRotation(self):
        java_super_call(super(AllBinaryHTMLImageRotationAnimation, self), "nextRotation")
        self.updateImage()
    

    def previousRotation(self):
        java_super_call(super(AllBinaryHTMLImageRotationAnimation, self), "previousRotation")
        self.updateImage()
    

    def updateImage(self):
        from ab.playn.core.CoreCanvas import CoreCanvas
        canvasSurface = self.canvasSurfaceArray[self.bufferedImageIndex]
        canvasSurface.save()
        self.imageRotationUtil.rotateImageCanvasSurfaceClear(self.originalImage, self.twoImages[self.bufferedImageIndex], canvasSurface, self.angleInfo.getAngle() + 90)
        self.alphaProcessor.setAlpha(self.imageModifierUtil, self.originalImage, self.twoImages[self.bufferedImageIndex], self.alphaP)
        self.imageRotationUtil.drawImage(self.originalImage, self.imageToShow, canvasSurface)
        canvasSurface.restore()
        self.swap()
    

    @java_hints(index="int")
    def setFrame(self, index):
        java_super_call(super(AllBinaryHTMLImageRotationAnimation, self), "setFrame", index)
        self.updateImage()
    

    def swap(self):
        self.imageToShow = self.twoImages[self.bufferedImageIndex]
        if self.bufferedImageIndex == 0:
            self.bufferedImageIndex = 1
        else:
            self.bufferedImageIndex = 0
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        graphics.drawImage(self.imageToShow, x, y, self.anchor)
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.media.image.ImageCopyUtil import ImageCopyUtil
# from org.allbinary.media.image.ImageModifierUtil import ImageModifierUtil
# from org.allbinary.media.image.ImageRotationUtil import ImageRotationUtil
# from org.microemu.device.playn.PlaynMutableImage import PlaynMutableImage
# from playn.core.CoreCanvas import CoreCanvas
# from playn.core.ImageImpl import ImageImpl
# from playn.core.PlayN import PlayN
# from playn.html.HtmlGraphics import HtmlGraphics
# from playn.html.HtmlImage import HtmlImage
from ab.org.allbinary.animation.image.AlphaBaseProcessor import AlphaBaseProcessor


