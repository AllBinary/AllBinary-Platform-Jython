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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.paint.ProcessPaintable import ProcessPaintable


@java_inherited_overloads
class BufferedGameCanvasPaintHelper(ProcessPaintable):
    MAX_IMAGES = 4
    def _java_defaults(self):
        vars(self).setdefault("gameCanvas", None)
        vars(self).setdefault("offScreenImage", None)
        vars(self).setdefault("previousImage", None)
        vars(self).setdefault("circularIndexUtil", None)
        vars(self).setdefault("drawCircularIndexUtil", None)
        vars(self).setdefault("anchor", 0)

    def _init_fields(self):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.NullCanvas import NullCanvas
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        self.gameCanvas = NullCanvas.NULL_CANVAS
        self.offScreenImage = [None] * (BufferedGameCanvasPaintHelper.MAX_IMAGES)
        self.previousImage = NullImage.NULL_IMAGE
        self.circularIndexUtil = CircularIndexUtil.createInstance(BufferedGameCanvasPaintHelper.MAX_IMAGES)
        self.drawCircularIndexUtil = CircularIndexUtil.createInstanceAt(((((BufferedGameCanvasPaintHelper.MAX_IMAGES - 1) + 0x80000000) & 0xFFFFFFFF) - 0x80000000), BufferedGameCanvasPaintHelper.MAX_IMAGES)
        self.anchor = Anchor.TOP_LEFT
    

    @java_hints(gameCanvas="AllBinaryGameCanvas")
    def __init__(self, gameCanvas):
        BufferedGameCanvasPaintHelper._java_defaults(self)
        super(BufferedGameCanvasPaintHelper, self).__init__()
        BufferedGameCanvasPaintHelper._init_fields(self)
        raise Exception("No Longer Used")
    

    def process(self):
        from ab.org.allbinary.graphics.displayable.MyCanvas import MyCanvas
        myCanvas = (self.gameCanvas)
        myCanvas.draw(self.offScreenImage[self.circularIndexUtil.getIndex()].getGraphics())
        self.circularIndexUtil.next()
        self.drawCircularIndexUtil.next()
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.previousImage = self.offScreenImage[self.drawCircularIndexUtil.getIndex()]
        graphics.drawImage(self.previousImage, 0, 0, self.anchor)
# from javax.microedition.lcdui.Canvas import Canvas
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullCanvas import NullCanvas
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.graphics.displayable.MyCanvas import MyCanvas
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil


