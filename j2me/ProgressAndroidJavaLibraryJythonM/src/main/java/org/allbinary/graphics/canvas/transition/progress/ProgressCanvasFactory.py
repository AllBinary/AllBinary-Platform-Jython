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
# package org.allbinary.graphics.canvas.transition.progress

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class ProgressCanvasFactory(object):
    PROGRESS_FORM_SCREEN = None
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.graphics.canvas.transition.progress.AndroidBasicTitleProgressBar import AndroidBasicTitleProgressBar
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.logic.NullUtil import NullUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        if ProgressCanvasFactory.PROGRESS_FORM_SCREEN == NullUtil.getInstance().NULL_OBJECT:
            ProgressCanvasFactory.PROGRESS_FORM_SCREEN = AndroidBasicTitleProgressBar(StringUtil.getInstance().EMPTY_STRING, BasicColorFactory.getInstance().BLACK, BasicColorFactory.getInstance().WHITE)
        return ProgressCanvasFactory.PROGRESS_FORM_SCREEN
    

    @staticmethod
    def getLazyInstance():
        from ab.org.allbinary.graphics.paint.NullPaintable import NullPaintable
        from ab.org.allbinary.graphics.paint.PaintableInterface import PaintableInterface
        return NullPaintable.getInstance()
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.paint.NullPaintable import NullPaintable
# from org.allbinary.graphics.paint.PaintableInterface import PaintableInterface
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.string.StringUtil import StringUtil


def _ProgressCanvasFactory_PROGRESS_FORM_SCREEN():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(ProgressCanvasFactory, "PROGRESS_FORM_SCREEN", _ProgressCanvasFactory_PROGRESS_FORM_SCREEN)

