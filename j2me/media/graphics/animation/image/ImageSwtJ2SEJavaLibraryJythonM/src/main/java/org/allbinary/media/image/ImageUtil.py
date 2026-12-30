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

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ImageUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.commonSeps = CommonSeps.getInstance()
        self.IIOIMAGE_POOL_NAME = "IIOIMAGE_POOL_NAME"
        self.CREATE_BUFFERED_IMAGE = "createBufferedImage"
    

    @staticmethod
    def getInstance():
        return ImageUtil.instance
    

    def __init__(self):
        ImageUtil._init_fields(self)
        try:
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.CONSTRUCTOR, e)
    

    @java_hints(width="int", height="int")
    def create(self, width, height):
        from ab.org.eclipse.swt.widgets.Display import Display
        from ab.org.microemu.app.BareMain import BareMain
        from ab.org.eclipse.swt.graphics.Image import Image
        display = BareMain.shell.getDisplay()
        return Image(display, width, height)
    

    # throws Exception
    @java_hints(bufferedImageArray="list[Image]", percent="int", scale="bool")
    def createBufferedImage(self, bufferedImageArray, percent, scale):
        from ab.org.eclipse.swt.graphics.ImageData import ImageData
        from ab.org.eclipse.swt.graphics.Image import Image
        size = len(bufferedImageArray)
        scaledBufferedImageArray = [None] * (size)
        bufferedImage = None
        imageData = None
        for index in range(0, size):
            bufferedImage = bufferedImageArray[index]
            imageData = bufferedImage.getImageData()
            newWidth = (java_idiv((_jw if [_jw for _jw in (imageData.width * percent,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 100))
            newHeight = (java_idiv((_jw if [_jw for _jw in (imageData.height * percent,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 100))
            scaledBufferedImageArray[index] = self.createBufferedImage5(bufferedImage, newWidth, newHeight, scale)
        return scaledBufferedImageArray
    

    # throws Exception
    @java_hints(bufferedImageArray="list[Image]", percent="float", scale="bool")
    def createBufferedImage2(self, bufferedImageArray, percent, scale):
        from ab.org.eclipse.swt.graphics.ImageData import ImageData
        from ab.org.eclipse.swt.graphics.Image import Image
        size = len(bufferedImageArray)
        scaledBufferedImageArray = [None] * (size)
        bufferedImage = None
        imageData = None
        for index in range(0, size):
            bufferedImage = bufferedImageArray[index]
            imageData = bufferedImage.getImageData()
            newWidth = java_d2i((float(imageData.width) * percent))
            newHeight = java_d2i((float(imageData.height) * percent))
            scaledBufferedImageArray[index] = self.createBufferedImage5(bufferedImage, newWidth, newHeight, scale)
        return scaledBufferedImageArray
    

    # throws Exception
    @java_hints(bufferedImageArray="list[Image]", width="int", height="int", scale="bool")
    def createBufferedImage3(self, bufferedImageArray, width, height, scale):
        from ab.org.eclipse.swt.graphics.Image import Image
        size = len(bufferedImageArray)
        scaledBufferedImageArray = [None] * (size)
        for index in range(0, size):
            scaledBufferedImageArray[index] = self.createBufferedImage5(bufferedImageArray[index], width, height, scale)
        return scaledBufferedImageArray
    

    # throws Exception
    @java_hints(bufferedImage="Image", newWidth="int", newHeight="int")
    def createBufferedImage4(self, bufferedImage, newWidth, newHeight):
        from ab.org.eclipse.swt.graphics.Image import Image
        return self.createBufferedImage5(bufferedImage, newWidth, newHeight, True)
    

    # throws Exception
    @java_hints(bufferedImage="Image", newWidth="int", newHeight="int", scale="bool")
    def createBufferedImage5(self, bufferedImage, newWidth, newHeight, scale):
        from ab.org.eclipse.swt.graphics.Image import Image
        return self.createBufferedImage6(bufferedImage, newWidth, newHeight, scale, False)
    

    # throws Exception
    @java_hints(bufferedImage="Image", newWidth="int", newHeight="int", scale="bool", allowTranslate="bool")
    def createBufferedImage6(self, bufferedImage, newWidth, newHeight, scale, allowTranslate):
        from ab.org.eclipse.swt.SWT import SWT
        from ab.org.eclipse.swt.graphics.GC import GC
        from ab.org.eclipse.swt.graphics.ImageData import ImageData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.eclipse.swt.graphics.Transform import Transform
        from ab.org.microemu.app.BareMain import BareMain
        from ab.org.eclipse.swt.graphics.Image import Image
        imageData = bufferedImage.getImageData()
        width = float(imageData.width)
        height = float(imageData.height)
        d_newWidth = float(newWidth)
        d_newHeight = float(newHeight)
        widthRatio = (d_newWidth / width if width else java_fdiv(d_newWidth, width))
        heightRatio = (d_newHeight / height if height else java_fdiv(d_newHeight, height))
        ratioX = 1.0
        ratioY = 1.0
        if scale:
            ratioX = widthRatio
            ratioY = heightRatio
        self.logUtil.putF(unicode(StringMaker().appendfloat(width).append(self.commonSeps.FORWARD_SLASH).appendfloat(height).append(self.commonSeps.COLON).appendint(newWidth).append(self.commonSeps.FORWARD_SLASH).appendint(newHeight).append(self.commonSeps.COLON).appendfloat(widthRatio).append(self.commonSeps.FORWARD_SLASH).appendfloat(heightRatio)), self, self.CREATE_BUFFERED_IMAGE)
        dx = 0.0
        dy = 0.0
        if not (scale) and allowTranslate:
            dx = (float(newWidth) - width) / 2.0
            dy = (float(newHeight) - height) / 2.0
            self.logUtil.putF(unicode(StringMaker().append("Translate dx: ").appendfloat(dx).append(" dy: ").appendfloat(dy)), self, self.CREATE_BUFFERED_IMAGE)
        newBufferedImage = Image(BareMain.shell.getDisplay(), newWidth, newHeight)
        gc = GC(newBufferedImage)
        affineTransform = Transform(gc.getDevice())
        affineTransform.scale(ratioX, ratioY)
        affineTransform.translate(dx, dy)
        gc.setTransform(affineTransform)
        gc.setAntialias(SWT.ON)
        gc.setInterpolation(SWT.HIGH)
        gc.drawImage(bufferedImage, 0, 0, bufferedImage.getBounds().width, bufferedImage.getBounds().height, 0, 0, newWidth, newHeight)
        gc.dispose()
        return newBufferedImage
    

    @java_hints(image="Image", parent="Composite", dx="int", dy="int", width="int", height="int")
    def drawTransformedImage(self, image, parent, dx, dy, width, height):
        from ab.org.eclipse.swt.SWT import SWT
        from ab.org.eclipse.swt.widgets.Canvas import Canvas
        from ab.org.eclipse.swt.widgets.Composite import Composite
        from ab.org.eclipse.swt.graphics.GC import GC
        from ab.org.eclipse.swt.events.PaintEvent import PaintEvent
        from ab.org.eclipse.swt.events.PaintListener import PaintListener
        from ab.org.eclipse.swt.graphics.Transform import Transform
        from ab.org.eclipse.swt.graphics.Image import Image
        imageCanvas = Canvas(parent, SWT.NONE)
        _java_listener_owner = self
        class _JavaListenerN70717(PaintListener):
            
            

            @java_hints(event="PaintEvent")
            def paintControl(self, event):
                from ab.org.eclipse.swt.SWT import SWT
                from ab.org.eclipse.swt.graphics.GC import GC
                from ab.org.eclipse.swt.events.PaintEvent import PaintEvent
                from ab.org.eclipse.swt.graphics.Transform import Transform
                gc = event.gc
                affineTransform = Transform(gc.getDevice())
                affineTransform.translate(float(dx), float(dy))
                gc.setAntialias(SWT.ON)
                gc.setInterpolation(SWT.HIGH)
                gc.drawImage(image, 0, 0, image.getBounds().width, image.getBounds().height, 0, 0, width, height)
        imageCanvas.addPaintListener(_JavaListenerN70717()
            )
        return imageCanvas
    

    @java_hints(bufferedImage="Image")
    def toString(self, bufferedImage):
        from ab.org.eclipse.swt.graphics.ImageData import ImageData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.eclipse.swt.graphics.Image import Image
        commonLabels = CommonLabels.getInstance()
        stringBuffer = StringMaker()
        imageData = bufferedImage.getImageData()
        stringBuffer.append(" org.eclipse.swt.graphics.Image: ")
        stringBuffer.append(commonLabels.WIDTH_LABEL)
        stringBuffer.appendint(imageData.width)
        stringBuffer.append(commonLabels.HEIGHT_LABEL)
        stringBuffer.appendint(imageData.height)
        stringBuffer.append(" Type: ")
        stringBuffer.appendint(imageData.type_)
        return unicode(stringBuffer)
# from org.eclipse.swt.SWT import SWT
# from org.eclipse.swt.widgets.Canvas import Canvas
# from org.eclipse.swt.widgets.Composite import Composite
# from org.eclipse.swt.graphics.GC import GC
# from org.eclipse.swt.graphics.ImageData import ImageData
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.eclipse.swt.events.PaintEvent import PaintEvent
# from org.eclipse.swt.events.PaintListener import PaintListener
# from org.eclipse.swt.graphics.Transform import Transform
# from org.eclipse.swt.widgets.Display import Display
# from org.microemu.app.BareMain import BareMain
# from org.eclipse.swt.graphics.Image import Image


def _ImageUtil_instance():
    return ImageUtil()

lazy_static(ImageUtil, "instance", _ImageUtil_instance)

