# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.form.item.ABCustomItem import ABCustomItem
from ab.org.allbinary.graphics.form.item.ABCustomItemInterface import ABCustomItemInterface


@java_inherited_overloads
class TileLayerItem(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(ABCustomItem, ABCustomItemInterface))
    def _java_defaults(self):
        vars(self).setdefault("tiledLayer", None)

    def _init_fields(self):
        if "tiledLayer" not in vars(self): self.tiledLayer = None
    

    def __init__(self, label, tiledLayer, layout, altText, backgroundBasicColor, foregroundBasicColor):
        TileLayerItem._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(TileLayerItem, self).__init__(label, backgroundBasicColor, foregroundBasicColor)
        TileLayerItem._init_fields(self)
        self.tiledLayer = tiledLayer
    

    def setOwner(self, owner):
        from ab.javax.microedition.lcdui.Screen import Screen
        pass
    

    def getMinimumWidth(self):
        return self.tiledLayer.getWidth()
    

    def getMinimumHeight(self):
        return self.tiledLayer.getHeight()
    

    def getMinContentHeight(self):
        return self.tiledLayer.getHeight()
    

    def getMinContentWidth(self):
        return self.tiledLayer.getWidth()
    

    def getPrefContentHeight(self, width):
        return self.tiledLayer.getHeight()
    

    def getPrefContentWidth(self, height):
        return self.tiledLayer.getWidth()
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.tiledLayer.setPosition(x, y, self.tiledLayer.getZP())
        self.tiledLayer.paint(graphics)
    

    def paintUnselected(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def getLabel(self):
        return java_super_call(super(TileLayerItem, self), "getLabel")
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Screen import Screen
# from org.allbinary.graphics.color.BasicColor import BasicColor


