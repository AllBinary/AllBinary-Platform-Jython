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
# package org.allbinary.media.graphics.geography.map

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class ColorFromEventUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        self.YELLOW = BasicColorFactory.getInstance().YELLOW
        self.COLOR_INT = int(self.YELLOW)

    def __init__(self):
        ColorFromEventUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return ColorFromEventUtil.instance
    

    def getForegroundColor(self, gameCanvasInterface):
        from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        color = self.YELLOW
        geographicMapCompositeInterface = gameCanvasInterface.getLayerManager()
        geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
        if geographicMapInterface is not None:
            foregroundBasicColor = geographicMapInterface.getForegroundBasicColor()
            color = foregroundBasicColor
        return color
# from org.allbinary.game.displayable.canvas.AllBinaryGameCanvas import AllBinaryGameCanvas
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory


def _ColorFromEventUtil_instance():
    return ColorFromEventUtil()

lazy_static(ColorFromEventUtil, "instance", _ColorFromEventUtil_instance)

