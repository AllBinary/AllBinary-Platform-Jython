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



class DemoCanvasProgressUtil(object):
    

    @staticmethod
    def showProgress(demoCanvas):
        DemoCanvasProgressUtil.showProgressOptionallyInTheBackground(demoCanvas, False)
    

    @staticmethod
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


