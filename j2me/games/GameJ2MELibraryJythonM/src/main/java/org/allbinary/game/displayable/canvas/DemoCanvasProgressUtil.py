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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class DemoCanvasProgressUtil(object):
    

    @staticmethod
    @java_hints(demoCanvas="DemoCanvas")
    def showProgress(demoCanvas):
        DemoCanvasProgressUtil.showProgressOptionallyInTheBackground(demoCanvas, False)
    

    @staticmethod
    @java_hints(demoCanvas="DemoCanvas", background="bool")
    def showProgressOptionallyInTheBackground(demoCanvas, background):
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.graphics.paint.PaintableComposite import PaintableComposite
        from ab.org.allbinary.graphics.paint.PaintableInterface import PaintableInterface
        progressCanvas = ProgressCanvasFactory.getInstance()
        progressCanvas.startBackground(background)
        paintableArray = [None] * (2)
        paintableArray[0] = progressCanvas
        paintableArray[1] = demoCanvas.getDefaultPaintableInterface()
        demoCanvas.setDefaultPaintableInterface(PaintableComposite(paintableArray))
        demoCanvas.setPaintableInterface(demoCanvas.getDefaultPaintableInterface())
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.graphics.paint.PaintableComposite import PaintableComposite
# from org.allbinary.graphics.paint.PaintableInterface import PaintableInterface


