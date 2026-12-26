# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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
# package org.allbinary.game.layer.item

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.form.item.ABCustomImageItem import ABCustomImageItem


@java_inherited_overloads
class LayerInterfaceFactoryImageItem(ABCustomImageItem):
    def _java_defaults(self):
        vars(self).setdefault("animationArray", None)
        vars(self).setdefault("layerInterfaceFactoryInterface", None)

    def _init_fields(self):
        if "animationArray" not in vars(self): self.animationArray = None
        if "layerInterfaceFactoryInterface" not in vars(self): self.layerInterfaceFactoryInterface = None
    

    @java_hints(label="str", img="Image", layout="int", altText="str", basicColor="BasicColor", animationArray="list[Animation]", layerInterfaceFactoryInterface="LayerInterfaceFactoryInterface")
    def __init__(self, label, img, layout, altText, basicColor, animationArray, layerInterfaceFactoryInterface):
        LayerInterfaceFactoryImageItem._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.layer.LayerInterfaceFactoryInterface import LayerInterfaceFactoryInterface
        super(LayerInterfaceFactoryImageItem, self).__init__(label, img, layout, altText, basicColor, 0)
        LayerInterfaceFactoryImageItem._init_fields(self)
        self.animationArray = animationArray
        self.layerInterfaceFactoryInterface = layerInterfaceFactoryInterface
    

    def getLayerInterfaceFactoryInterface(self):
        from ab.org.allbinary.layer.LayerInterfaceFactoryInterface import LayerInterfaceFactoryInterface
        return self.layerInterfaceFactoryInterface
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(LayerInterfaceFactoryImageItem, self), "paintXY", graphics, x, y)
        index = len(self.animationArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            self.animationArray[index].paintXY(graphics, x, y)
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.layer.LayerInterfaceFactoryInterface import LayerInterfaceFactoryInterface


