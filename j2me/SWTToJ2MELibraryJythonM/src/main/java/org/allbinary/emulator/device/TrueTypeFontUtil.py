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
# package org.allbinary.emulator.device

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.emulator.device.TrueTypeFontUtilBase import TrueTypeFontUtilBase


#TTF
@java_inherited_overloads
class TrueTypeFontUtil(TrueTypeFontUtilBase):
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("preResourceImageUtil", None)
        vars(self).setdefault("widthFloatArray", None)
        vars(self).setdefault("fontImage", None)
        vars(self).setdefault("widthScale", 0.0)

    def _init_fields(self):
        from ab.org.allbinary.image.PreResourceImageUtil import PreResourceImageUtil
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        self.preResourceImageUtil = PreResourceImageUtil.getInstance()
        if "widthFloatArray" not in vars(self): self.widthFloatArray = None
        self.fontImage = OpenGLESImage.NULL_OPENGL_IMAGE
        if "widthScale" not in vars(self): self.widthScale = 0.0
    

    @staticmethod
    def getInstance():
        return TrueTypeFontUtil.instance
    

    def __init__(self):
        TrueTypeFontUtil._java_defaults(self)
        from ab.org.allbinary.AvianUtil import AvianUtil
        super(TrueTypeFontUtil, self).__init__(2)
        TrueTypeFontUtil._init_fields(self)
        if java_predicate(AvianUtil, "isAvian"):
            self.widthFloatArray = [1504.0, 967.0, 527.0, 961.0, 957.0, 1087.0, 920.0, 954.0, 973.0, 961.0, 955.0, 1296.0, 1013.0, 1106.0, 1167.0, 815.0, 815.0, 1216.0, 1110.0, 170.0, 520.0, 1056.0, 815.0, 1448.0, 1142.0, 1345.0, 927.0, 1345.0, 1030.0, 920.0, 1096.0, 1119.0, 1219.0, 1841.0, 1166.0, 1147.0, 1005.0, 879.0, 965.0, 792.0, 964.0, 927.0, 753.0, 1034.0, 916.0, 196.0, 469.0, 877.0, 166.0, 1563.0, 916.0, 1007.0, 965.0, 964.0, 631.0, 777.0, 649.0, 917.0, 1026.0, 1548.0, 993.0, 1028.0, 795.0, 241.0, 798.0, 241.0, 905.0, 1477.0, 393.0, 961.0, 961.0, 961.0, 961.0, 555.0, 1029.0, 1010.0, 1378.0, 952.0, 952.0, 952.0, 952.0, 463.0, 463.0, 926.0, 961.0, 491.0, 930.0, 457.0, 457.0, 644.0, 643.0, 326.0, 186.0, 1219.0, 241.0, 1599.0, 961.0, 302.0, 711.0, 961.0, 961.0, 710.0, 141.0, 1504.0, 1504.0, 1504.0, 1504.0, 1504.0, 1504.0, 1504.0, 1504.0]
        else:
            self.widthFloatArray = [1504.0, 967.0, 527.0, 961.0, 957.0, 1087.0, 920.0, 954.0, 973.0, 961.0, 955.0, 1296.0, 1013.0, 1106.0, 1167.0, 815.0, 815.0, 1216.0, 1110.0, 170.0, 520.0, 1056.0, 815.0, 1448.0, 1142.0, 1345.0, 927.0, 1345.0, 1030.0, 920.0, 1096.0, 1119.0, 1219.0, 1841.0, 1166.0, 1147.0, 1005.0, 879.0, 965.0, 792.0, 964.0, 927.0, 753.0, 1034.0, 916.0, 196.0, 469.0, 877.0, 166.0, 1563.0, 916.0, 1007.0, 965.0, 964.0, 631.0, 777.0, 649.0, 917.0, 1026.0, 1548.0, 993.0, 1028.0, 795.0, 241.0, 798.0, 241.0, 905.0, 1477.0, 393.0, 961.0, 555.0, 1029.0, 1010.0, 1378.0, 952.0, 463.0, 463.0, 926.0, 961.0, 491.0, 930.0, 457.0, 457.0, 644.0, 643.0, 326.0, 186.0, 1219.0, 241.0, 1599.0, 961.0, 302.0, 711.0, 961.0, 961.0, 710.0, 141.0, 1504.0, 1504.0]
        self.widthScale = (1.2 if (self.scale == 2) else 1.0)
    

    @java_hints(gl="GL10", filename="str", cellSize="int", basicColor="BasicColor")
    def getFontBitmapGL(self, gl, filename, cellSize, basicColor):
        from ab.javax.microedition.khronos.opengles.GL10 import GL10
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        from ab.org.allbinary.graphics.opengles.OpenGLCapabilities import OpenGLCapabilities
        from ab.org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            if self.fontImage is OpenGLESImage.NULL_OPENGL_IMAGE:
                canvasStrings = CanvasStrings.getInstance()
                openGLCapabilities = OpenGLCapabilities.getInstance()
                if openGLCapabilities.isTextureSizeValid(1024) and self.scale == 2:
                    FONT_ATLAS_1024 = "/font_1024.png"
                    image = Image.createImageFromInputStream(ResourceUtil.getInstance().getResourceAsStream(FONT_ATLAS_1024))
                    image.setName(canvasStrings.FONT_ATLAS)
                    self.fontImage = self.preResourceImageUtil.encapsulate(image)
                elif openGLCapabilities.isTextureSizeValid(512):
                    FONT_ATLAS_512 = "/font_512.png"
                    image = Image.createImageFromInputStream(ResourceUtil.getInstance().getResourceAsStream(FONT_ATLAS_512))
                    image.setName(canvasStrings.FONT_ATLAS)
                    self.fontImage = self.preResourceImageUtil.encapsulate(image)
                else:
                    FONT_ATLAS_512 = "/font_512.png"
                    image = Image.createImageFromInputStream(ResourceUtil.getInstance().getResourceAsStream(FONT_ATLAS_512))
                    image.setName(canvasStrings.FONT_ATLAS)
                    self.fontImage = self.preResourceImageUtil.encapsulate(image)
                return self.fontImage
            else:
                return self.fontImage
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            PreLogUtil.putOE(commonStrings.EXCEPTION, self, commonStrings.EXCEPTION, e)
            raise RuntimeError()
    

    def saveFontAtlasAsFile(self):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.eclipse.swt.SWT import SWT
        from ab.org.eclipse.swt.graphics.ImageData import ImageData
        from ab.org.eclipse.swt.graphics.ImageLoader import ImageLoader
        from ab.org.eclipse.swt.graphics.PaletteData import PaletteData
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        image = self.getFontBitmap(None, self.cellSize, BasicColorFactory.getInstance().WHITE)
        imageLoader = ImageLoader()
        width = image.getWidth()
        height = image.getHeight()
        pixels = [0] * (((((width * height) + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        image.getRGB(pixels, 0, width, 0, 0, width, height)
        imageData = ImageData(width, height, 32, PaletteData(0xFF0000, 0xFF00, 0xFF))
        for index in range(0, len(pixels)):
            pixels[index] &= 0xFFFFFF
        for row in range(0, height):
            getattr(imageData, "setPixels_j5_2", imageData.setPixels)(0, row, width, pixels, (_jw if [_jw for _jw in (row * width,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        imageData.transparentPixel = imageData.getPixel(0, 0)
        imageLoader.data = [imageData]
        imageLoader.save((_js if [_js for _js in (CommonSeps.getInstance().PERIOD,)][0] is not None else "null") + (_js if [_js for _js in (CanvasStrings.getInstance().FONT_ATLAS,)][0] is not None else "null"), SWT.IMAGE_PNG)
    

    @java_hints(filename="str", cellSize="int", basicColor="BasicColor")
    def getFontBitmap(self, filename, cellSize, basicColor):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        cellsPerRow2 = (_jw if [_jw for _jw in (self.CELLS_PER_ROW * 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        cellsPerRow3 = (_jw if [_jw for _jw in (self.CELLS_PER_ROW * 3,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        cellsPerRow4 = (_jw if [_jw for _jw in (self.CELLS_PER_ROW * 4,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        cellsPerRow5 = (_jw if [_jw for _jw in (self.CELLS_PER_ROW * 5,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        cellsPerRow6 = (_jw if [_jw for _jw in (self.CELLS_PER_ROW * 6,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        cellsPerRow7 = (_jw if [_jw for _jw in (self.CELLS_PER_ROW * 7,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        image = Image.createImageWH(self.textureSize, self.textureSize)
        graphics = image.getGraphics()
        graphics.setColor(int(basicColor))
        biggestHeight = 0
        bounds = Rectangle(PointFactory.getInstance().createXY(0, 0), cellSize, cellSize)
        x = 0
        y = 0
        for index in range(0, self.size):
            self.characterArray.__setitem__(0, self.pattern[index])
            self._characterWidth.__setitem__(index, bounds.getMaxX())
            if bounds.getMaxY() - bounds.getPoint().getX() > biggestHeight:
                biggestHeight = bounds.getMaxY() - bounds.getPoint().getX()
            x = (_jw if [_jw for _jw in ((java_irem(index, self.CELLS_PER_ROW)) * cellSize,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            x = (_jw if [_jw for _jw in (x + (int(cellSize) >> (int(1) & 31)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            x = (_jw if [_jw for _jw in (x - (int(self._characterWidth[index]) >> (int(1) & 31)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            y = (_jw if [_jw for _jw in (-int(cellSize) >> (int(1) & 31),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if index >= self.CELLS_PER_ROW:
                y = (_jw if [_jw for _jw in (y + cellSize,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if index >= cellsPerRow2:
                y = (_jw if [_jw for _jw in (y + cellSize,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if index >= cellsPerRow3:
                y = (_jw if [_jw for _jw in (y + cellSize,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if index >= cellsPerRow4:
                y = (_jw if [_jw for _jw in (y + cellSize,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if index >= cellsPerRow5:
                y = (_jw if [_jw for _jw in (y + cellSize,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if index >= cellsPerRow6:
                y = (_jw if [_jw for _jw in (y + cellSize,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            if index >= cellsPerRow7:
                y = (_jw if [_jw for _jw in (y + cellSize,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            y = (_jw if [_jw for _jw in (y + cellSize,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            y = (_jw if [_jw for _jw in (y - (int(cellSize) >> (int(2) & 31)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            graphics.drawChar(self.characterArray[0], x, y, 0)
        return image
    

    @java_hints(filename="str", fontSize="int")
    def getFontWidths(self, filename, fontSize):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        for index in range(0, self.size):
            self.characterArray.__setitem__(0, self.pattern[index])
            if self.characterArray[0] == ' ':
                self._characterWidth[index] = (java_idiv(fontSize, 4))
            else:
                shortPatternIndex = self.shortPattern.find(self.characterArray[0])
                w = (_jw if [_jw for _jw in (java_d2i((self.widthFloatArray[shortPatternIndex] / 75.0)) + 19,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                self._characterWidth[index] = w
                if self.characterArray[0] == '.' or self.characterArray[0] == '1':
                    self._characterWidth[index] = self._characterWidth[index] + 4 if self._characterWidth[index] <= 2147483643 else self._characterWidth[index] - 4294967292
                if self.characterArray[0] >= 'a' and self.characterArray[0] < 'k':
                    self._characterWidth[index] = self._characterWidth[index] - 2 if self._characterWidth[index] >= -2147483646 else self._characterWidth[index] + 4294967294
                if self.characterArray[0] >= 'k' and self.characterArray[0] < 'v':
                    self._characterWidth[index] = self._characterWidth[index] - 4 if self._characterWidth[index] >= -2147483644 else self._characterWidth[index] + 4294967292
                if self.characterArray[0] >= 'v' and self.characterArray[0] < 'z':
                    self._characterWidth[index] = self._characterWidth[index] - 8 if self._characterWidth[index] >= -2147483640 else self._characterWidth[index] + 4294967288
                if self.characterArray[0] == 'D':
                    self._characterWidth[index] = self._characterWidth[index] - 4 if self._characterWidth[index] >= -2147483644 else self._characterWidth[index] + 4294967292
                if self.characterArray[0] >= 'A' and self.characterArray[0] <= 'Z':
                    self._characterWidth[index] = self._characterWidth[index] - 2 if self._characterWidth[index] >= -2147483646 else self._characterWidth[index] + 4294967294
            self._characterWidth[index] = java_d2i((float(self._characterWidth[index]) * self.widthScale))
        return self._characterWidth
# from javax.microedition.khronos.opengles.GL10 import GL10
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from org.eclipse.swt.SWT import SWT
# from org.eclipse.swt.graphics.ImageData import ImageData
# from org.eclipse.swt.graphics.ImageLoader import ImageLoader
# from org.eclipse.swt.graphics.PaletteData import PaletteData
# from org.allbinary.AvianUtil import AvianUtil
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
# from org.allbinary.graphics.opengles.OpenGLCapabilities import OpenGLCapabilities
# from org.allbinary.image.PreResourceImageUtil import PreResourceImageUtil
# from org.allbinary.image.opengles.OpenGLESImage import OpenGLESImage
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings


def _TrueTypeFontUtil_instance():
    return TrueTypeFontUtil()

lazy_static(TrueTypeFontUtil, "instance", _TrueTypeFontUtil_instance)

